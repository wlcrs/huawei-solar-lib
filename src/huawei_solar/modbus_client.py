"""Low-level Modbus logic."""

import asyncio
import logging
import struct
from collections.abc import Awaitable, Callable
from contextlib import suppress
from typing import Literal, TypeVar

import tenacity
from tenacity import (
    AsyncRetrying,
    retry_if_exception_type,
    stop_after_attempt,
    stop_after_delay,
    wait_exponential,
    wait_fixed,
)
from tmodbus import AsyncModbusClient, AsyncRtuTransport, AsyncSmartTransport, AsyncTcpTransport
from tmodbus.exceptions import ModbusConnectionError, ModbusResponseError, TModbusError
from tmodbus.pdu.base import BaseClientPDU
from tmodbus.utils.crc import calculate_crc16

from .exceptions import ConnectionInterruptedException, DecodeError, FileNotReadyError, ReadException
from .modbus_pdu import (
    CompleteUploadPDU,
    HuaweiReadDeviceIdentificationPDU,
    LoginPDU,
    LoginRequestChallengePDU,
    PerformanceDataFrame,
    PerformanceDataPDU,
    PermissionDeniedError,
    StartFileUpload,
    StartFileUploadPDU,
    UploadFileFramePDU,
)
from .register_client import RegisterAwareModbusClient

_LOGGER = logging.getLogger(__name__)

T = TypeVar("T")
RT = TypeVar("RT")


DEFAULT_TCP_PORT = 502
DEFAULT_BAUDRATE = 9600

DEFAULT_UNIT_ID = 0
DEFAULT_TIMEOUT = 15  # especially the SDongle can react quite slowly
DEFAULT_SCAN_TIMEOUT = 5  # short timeout for scanning — responding devices reply in milliseconds
DEFAULT_WAIT_AFTER_CONNECT = 1.0
DEFAULT_COOLDOWN_TIME = 0.05
DEFAULT_MAX_CONSECUTIVE_TIMEOUTS = 5
WAIT_FOR_CONNECTION_TIMEOUT = 5
WAIT_FOR_LOGIN_TIMEOUT = 5

HEARTBEAT_REGISTER = 49999

MAX_U8 = 0xFF
MAX_U32 = 0xFFFFFFFF

FILE_UPLOAD_MAX_RETRIES = 6
FILE_UPLOAD_RETRY_TIMEOUT = 10

# Waiting and retrying a file read is done by HuaweiSolarDevice.read_file, outside the device's update lock.
# A device that is still preparing a file answers the start frame with TLV 0x62 (progress %): FusionSolar sends the
# start frame again after 3 s (ModbusDownloadFile, op6 DEFAULT_PREPARE_INTERVAL). It retries "busy" (exception 0x06,
# and Huawei's 0xB0) every 10 s (op6 DEFAULT_RETRY_INTERVAL).
FILE_PREPARE_RETRY_INTERVAL = 3
FILE_BUSY_RETRY_INTERVAL = 10
FILE_BUSY_EXCEPTION_CODES = frozenset({0x06, 0xB0})
FILE_READ_RETRIES = 1
# Exception codes on the end frame of an empty file that FusionSolar accepts as "empty file" (device failure, busy).
_EMPTY_FILE_END_FRAME_EXCEPTION_CODES = frozenset({0x04, 0x06})
_MAX_FILE_FRAME_NO = 0xFFFF


RECONNECT_RETRY_STRATEGY = AsyncRetrying(
    wait=wait_exponential(multiplier=1, min=1, max=10),
    # Stop trying to reconnect if the connection has not been re-established within 1 minute
    stop=stop_after_delay(60),
    after=lambda retry_call_state: _LOGGER.debug(
        "Backing off before reconnect for %0.1fs after %d tries",
        retry_call_state.upcoming_sleep,
        retry_call_state.attempt_number,
    ),
)


def log_invalid_response(retry_state: "tenacity.RetryCallState") -> None:
    """Log an invalid response."""
    if retry_state.outcome:
        if e := retry_state.outcome.exception():
            _LOGGER.debug(
                "Backing off for %0.1fs after exception response %s",
                retry_state.upcoming_sleep,
                e,
            )
        else:
            _LOGGER.debug(
                "Backing off for %0.1fs after invalid response %s",
                retry_state.upcoming_sleep,
                retry_state.outcome.result(),
            )
    else:
        _LOGGER.debug(
            "Backing off for %0.1fs before retrying request",
            retry_state.upcoming_sleep,
        )


RESPONSE_RETRY_STRATEGY = AsyncRetrying(
    wait=wait_exponential(multiplier=1, min=1, max=10),
    # Retry up to 3 times on invalid response
    stop=stop_after_attempt(3),
    retry=retry_if_exception_type(TimeoutError),
    reraise=True,
    after=log_invalid_response,
)

# No retries for scanning: if a device doesn't respond on the first attempt, it's not there.
SCAN_RESPONSE_RETRY_STRATEGY = AsyncRetrying(
    wait=wait_fixed(1),
    stop=stop_after_attempt(2),
    reraise=True,
)


class TimeoutAwareSmartTransport(AsyncSmartTransport):
    """Smart transport that forces a reconnect after repeated timeouts."""

    def __init__(  # noqa: PLR0913
        self,
        base_transport: AsyncTcpTransport | AsyncRtuTransport,
        *,
        consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
        wait_between_requests: float = 0.0,
        wait_after_connect: float = 0.0,
        auto_reconnect: bool | AsyncRetrying = True,
        on_reconnected: Callable[[], Awaitable[None] | None] | None = None,
        on_connection_lost: Callable[[Exception | None], None] | None = None,
        response_retry_strategy: AsyncRetrying | None = None,
        retry_on_device_busy: bool = True,
        retry_on_device_failure: bool = False,
    ) -> None:
        """Initialize the timeout-aware smart transport."""
        self.consecutive_timeouts_before_reconnect = consecutive_timeouts_before_reconnect
        self._consecutive_timeouts = 0
        self._closed_on_request = False
        super().__init__(
            base_transport,
            wait_between_requests=wait_between_requests,
            wait_after_connect=wait_after_connect,
            auto_reconnect=auto_reconnect,
            on_reconnected=on_reconnected,
            on_connection_lost=on_connection_lost,
            response_retry_strategy=response_retry_strategy,
            retry_on_device_busy=retry_on_device_busy,
            retry_on_device_failure=retry_on_device_failure,
        )

    async def open(self) -> None:
        """Open the connection. This also re-enables auto-reconnect after close()."""
        async with self._communication_lock:
            # cleared under the lock, so a request queued before this open() still sees the closed state
            self._closed_on_request = False
            self._must_reconnect = False
            await self._open()

    async def close(self) -> None:
        """Close the connection, and do not reconnect until open() is called again.

        Without this, a request that was queued while the connection was being closed (for example the next request
        of a batch read, or a read that was waiting for the update lock) would reopen the connection through
        auto-reconnect, and that connection would stay open.
        """
        self._closed_on_request = True
        await super().close()

    async def _do_auto_reconnect(self) -> None:
        """Reconnect to the Modbus device and reset consecutive timeouts."""
        if self._closed_on_request:
            msg = "The connection was closed and is not reopened until connect() is called"
            raise ModbusConnectionError(msg)
        await super()._do_auto_reconnect()
        self._consecutive_timeouts = 0

    async def send_and_receive(self, unit_id: int, pdu: BaseClientPDU[RT]) -> RT:
        """Send a request and force a reconnect after repeated timeouts."""
        if self._closed_on_request and not self._communication_lock.locked():
            # closed and idle: fail at once instead of going through the retry strategy
            msg = "The connection was closed and is not reopened until connect() is called"
            raise ModbusConnectionError(msg)
        try:
            response: RT = await super().send_and_receive(unit_id, pdu)
        except TimeoutError:
            self._consecutive_timeouts += 1
            if self._consecutive_timeouts >= self.consecutive_timeouts_before_reconnect:
                _LOGGER.warning(
                    "Reached %d consecutive timeouts; forcing reconnect on the next request",
                    self._consecutive_timeouts,
                )
                self._must_reconnect = True
            raise
        else:
            self._consecutive_timeouts = 0
            return response


class AsyncHuaweiSolarClient(RegisterAwareModbusClient, AsyncModbusClient):
    """Async client to Huawei Solar devices."""

    def for_unit_id(self, unit_id: int) -> "AsyncHuaweiSolarClient":
        """Get a copy of this client for a different unit ID."""
        if unit_id == self.unit_id:
            return self
        return AsyncHuaweiSolarClient(self.transport, unit_id=unit_id, word_order=self.word_order)

    async def read_device_identification(
        self,
        device_code: Literal[0x01, 0x02, 0x03, 0x04],
        object_id: int,
    ) -> dict[int, bytes]:
        """Read Device Identification (Function Code 0x2B/0x0E)."""
        result: dict[int, bytes] = {}
        more = True
        number_of_objects: int | None = None
        requested_object_ids: set[int] = set()
        while more:
            if object_id in requested_object_ids:
                _LOGGER.warning(
                    "Device repeated object id %#04x while streaming device identification; "
                    "stopping with the objects collected so far.",
                    object_id,
                )
                break
            requested_object_ids.add(object_id)

            response = await self.execute(
                HuaweiReadDeviceIdentificationPDU(read_device_id_code=device_code, object_id=object_id)
            )
            result.update(response.objects)
            more = response.more
            object_id = response.next_object_id

            if number_of_objects is None:
                number_of_objects = response.number_of_objects
            elif number_of_objects != response.number_of_objects:
                _LOGGER.warning(
                    "Number of objects changed between requests: was %d, now %d",
                    number_of_objects,
                    response.number_of_objects,
                )

        return result

    async def get_file(
        self,
        file_type: int,
        customized_data: bytes | None = None,
    ) -> bytes:
        """Read a 'file' via Modbus.

        As defined by the 'Uploading Files' process described in 6.3.7.1 of
        the Solar Inverter Modbus Interface Definitions PDF, with the robustness of the FusionSolar app
        (ModbusDownloadFile):

        - When the device answers the start frame with "still preparing the file" (TLV 0x62 below 100 %),
          FileNotReadyError is raised at once: an empty result would read as an empty file (e.g. "no active
          alarms"). This method does not wait or retry; HuaweiSolarDevice.read_file does, without holding the
          device lock.
        - Data frames are requested until the announced number of bytes has been received; extra bytes are cut off.
        - An empty file is returned without checking its CRC, and exception 0x04/0x06 on its end frame is accepted.
        - When a data frame fails, the end frame is still sent to close the transfer.
        """
        _LOGGER.debug(
            "Reading file %#x from server %d",
            file_type,
            self.unit_id,
        )
        try:
            start_upload_response = await self._start_file_upload(file_type, customized_data or b"")

            file_length = start_upload_response.file_length
            data_frame_length = start_upload_response.frame_length_override or start_upload_response.data_frame_length
            if file_length > 0 and data_frame_length == 0:
                msg = f"Device announced file {file_type:#x} of {file_length} bytes with a frame length of 0"
                raise DecodeError(msg)

            try:
                file_data = await self._read_file_frames(file_type, file_length)
            except (ModbusResponseError, DecodeError, ValueError, struct.error):
                await self._abort_file_upload(file_type)
                raise

            file_crc = await self._complete_file_upload(file_type, file_length)

        except PermissionDeniedError:
            raise
        except ModbusResponseError as err:
            msg = f"Failed to read file {file_type:#x}: received {type(err).__name__}"
            raise ReadException(msg, modbus_exception_code=err.error_code) from err
        except ModbusConnectionError as err:
            _LOGGER.exception("Connection error while reading file %#x", file_type)
            msg = f"Connection failed when trying to read file {file_type:#x}"
            raise ConnectionInterruptedException(msg) from err
        except TModbusError as err:
            msg = f"Failed to read file {file_type:#x}: {err}"
            raise ReadException(msg) from err
        except (ValueError, struct.error) as err:
            msg = f"Invalid response while reading file {file_type:#x}: {err}"
            raise DecodeError(msg) from err

        if file_crc is None:
            # FusionSolar does not check the CRC of an empty file (uploadFinishResp)
            return b""

        # swap upper and lower two bytes to match how computeCRC works
        swapped_crc = ((file_crc << 8) & 0xFF00) | ((file_crc >> 8) & 0x00FF)

        if (calculated_crc := int.from_bytes(calculate_crc16(file_data))) != swapped_crc:
            msg = (
                f"Computed CRC {calculated_crc:04x} for file {file_type} "
                f"does not match expected value {swapped_crc:04x}"
            )
            raise DecodeError(msg)

        return file_data

    async def _start_file_upload(self, file_type: int, customized_data: bytes) -> StartFileUpload:
        """Send the start frame; raise FileNotReadyError when the device is still preparing the file."""
        response = await self.execute(StartFileUploadPDU(file_type=file_type, customised_data=customized_data))
        if response.prepare_progress is not None or response.frame_length_override is not None:
            _LOGGER.debug(
                "Start response for file %#x: length %d, frame length %d, prepare progress %s, "
                "frame length override %s",
                file_type,
                response.file_length,
                response.data_frame_length,
                response.prepare_progress,
                response.frame_length_override,
            )
        if response.is_preparing:
            msg = f"File {file_type:#x} on server {self.unit_id} is still being prepared ({response.prepare_progress}%)"
            raise FileNotReadyError(msg, progress=response.prepare_progress)
        return response

    async def _complete_file_upload(self, file_type: int, file_length: int) -> int | None:
        """Send the end frame and return the file CRC, or None for an empty file (whose CRC is not checked).

        Like FusionSolar, exception 0x04/0x06 on the end frame of an empty file still means "empty file".
        """
        try:
            file_crc = await self.execute(CompleteUploadPDU(file_type=file_type))
        except ModbusResponseError as err:
            if file_length == 0 and err.error_code in _EMPTY_FILE_END_FRAME_EXCEPTION_CODES:
                _LOGGER.debug("Exception %#04x on the end frame of empty file %#x: ignored", err.error_code, file_type)
                return None
            raise
        return None if file_length == 0 else file_crc

    async def _read_file_frames(self, file_type: int, file_length: int) -> bytes:
        """Request data frames until `file_length` bytes have been received (FusionSolar uploadDataResp)."""
        file_data = bytearray()
        frame_no = 0
        while len(file_data) < file_length:
            if frame_no > _MAX_FILE_FRAME_NO:
                msg = f"File {file_type:#x} of {file_length} bytes does not fit in {_MAX_FILE_FRAME_NO + 1} frames"
                raise DecodeError(msg)
            response = await self.execute(UploadFileFramePDU(file_type=file_type, frame_no=frame_no))
            if response.frame_no != frame_no:
                msg = f"Requested frame {frame_no} of file {file_type:#x}, received frame {response.frame_no}"
                raise DecodeError(msg)
            if not response.frame_data:
                msg = f"Empty frame {frame_no} of file {file_type:#x} after {len(file_data)} of {file_length} bytes"
                raise DecodeError(msg)
            file_data += response.frame_data
            frame_no += 1

        if len(file_data) > file_length:
            _LOGGER.debug("Ignoring %d bytes beyond the length of file %#x", len(file_data) - file_length, file_type)
        return bytes(file_data[:file_length])

    async def _abort_file_upload(self, file_type: int) -> None:
        """Send the end frame after a failed data frame, as FusionSolar does; errors are ignored."""
        with suppress(TModbusError, ValueError, struct.error):
            await self.execute(CompleteUploadPDU(file_type=file_type))

    async def get_performance_data_frames(
        self,
        request_type: int,
        start_time: int,
        end_time: int,
    ) -> list[PerformanceDataFrame]:
        """Read all pages of a historical performance data request."""
        validate_performance_data_request(request_type, start_time, end_time)
        frames: list[PerformanceDataFrame] = []
        try:
            for frame_index in range(256):  # The frame index is an unsigned byte.
                frame = await self.execute(PerformanceDataPDU(frame_index, request_type, start_time, end_time))
                frames.append(frame)
                if not frame.more:
                    return frames
        except PermissionDeniedError:
            raise
        except ModbusResponseError as err:
            msg = f"Failed to read performance data type {request_type:#x}: received {type(err).__name__}"
            raise ReadException(msg, modbus_exception_code=err.error_code) from err
        except ModbusConnectionError as err:
            msg = f"Connection failed when trying to read performance data type {request_type:#x}"
            raise ConnectionInterruptedException(msg) from err
        except TModbusError as err:
            msg = f"Failed to read performance data type {request_type:#x}: {err}"
            raise ReadException(msg) from err
        except ValueError as err:
            msg = f"Could not decode performance data type {request_type:#x}: {err}"
            raise DecodeError(msg) from err

        msg = "Device indicated more performance data after frame 255"
        raise DecodeError(msg)

    async def login(self, username: str, password: str) -> bool:
        """Login onto the inverter."""
        _LOGGER.debug("Logging in '%s'", username)
        # this circumvents the locking issue when using self.execute which locks on
        # _communication_lock in AsyncSmartTransport.send_and_receive
        assert isinstance(self.transport, AsyncSmartTransport)
        try:
            inverter_challenge = await self.transport.base_transport.send_and_receive(
                self.unit_id,
                LoginRequestChallengePDU(),
            )

            logged_in = await self.transport.base_transport.send_and_receive(
                self.unit_id,
                LoginPDU(username, password, inverter_challenge),
            )
        except ModbusResponseError as err:
            msg = f"Failed to login: received {type(err).__name__}"
            raise ReadException(msg, modbus_exception_code=err.error_code) from err
        except ModbusConnectionError as err:
            _LOGGER.exception("Connection error while logging in")
            msg = "Connection failed when trying to login"
            raise ConnectionInterruptedException(msg) from err
        except TModbusError as err:
            msg = f"Failed to login: {err}"
            raise ReadException(msg) from err

        if logged_in:
            # Make sure we re-login after a reconnect
            assert isinstance(self.transport, AsyncSmartTransport)

            async def login_on_reconnect() -> None:
                """Login again after a reconnect."""
                _LOGGER.info("Reconnected to inverter, logging in again")
                logged_in_again = await self.login(username, password)
                if not logged_in_again:
                    _LOGGER.error("Failed to login after reconnect. Will not try again")
                    assert isinstance(self.transport, AsyncSmartTransport)
                    self.transport.on_reconnected = None
                else:
                    _LOGGER.info("Successfully logged in again after reconnect")

            async def login_on_reconnect_with_timeout() -> None:
                """Login again after a reconnect, with timeout."""
                return await asyncio.wait_for(login_on_reconnect(), timeout=WAIT_FOR_LOGIN_TIMEOUT)

            self.transport.on_reconnected = login_on_reconnect_with_timeout

        return logged_in

    async def heartbeat(self) -> bool:
        """Perform the heartbeat command. Only useful when maintaining a session."""
        if not self.connected:
            return False
        try:
            # 49999 is the magic register used to keep the connection alive
            await self.write_single_register(
                HEARTBEAT_REGISTER,
                0x1,
            )
        except ModbusResponseError as e:
            _LOGGER.warning("Received an error response when writing to the heartbeat register: %02x", e.error_code)
            return False
        except TModbusError:
            _LOGGER.exception("Exception during heartbeat")
            return False
        else:
            _LOGGER.debug("Heartbeat succeeded")
            return True


def validate_performance_data_request(request_type: int, start_time: int, end_time: int) -> None:
    """Raise ValueError if a performance data request does not fit the 0x41/0x36 request fields."""
    if not 0 <= request_type <= MAX_U8:
        msg = f"Performance data request type must fit in one byte, got {request_type}"
        raise ValueError(msg)
    if not (0 <= start_time <= MAX_U32 and 0 <= end_time <= MAX_U32):
        msg = f"Performance data time window must be unsigned 32-bit epochs, got {start_time}..{end_time}"
        raise ValueError(msg)
    if start_time > end_time:
        msg = f"Performance data start_time ({start_time}) must not exceed end_time ({end_time})"
        raise ValueError(msg)


def create_client(
    transport: AsyncTcpTransport | AsyncRtuTransport,
    *,
    unit_id: int = DEFAULT_UNIT_ID,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolar instance."""
    # Wrap the transport in a smart transport to add auto-reconnect and cooldown between requests

    smart_transport = TimeoutAwareSmartTransport(
        transport,
        auto_reconnect=RECONNECT_RETRY_STRATEGY,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        response_retry_strategy=RESPONSE_RETRY_STRATEGY,
        retry_on_device_busy=True,
        retry_on_device_failure=True,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )
    return AsyncHuaweiSolarClient(smart_transport, unit_id=unit_id)


def create_scan_client(
    transport: AsyncTcpTransport | AsyncRtuTransport,
    *,
    unit_id: int = DEFAULT_UNIT_ID,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolarClient optimized for device scanning.

    Uses no retries so non-responding unit IDs are skipped quickly instead of
    being retried multiple times with backoff.
    """
    smart_transport = TimeoutAwareSmartTransport(
        transport,
        auto_reconnect=RECONNECT_RETRY_STRATEGY,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        response_retry_strategy=SCAN_RESPONSE_RETRY_STRATEGY,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )
    return AsyncHuaweiSolarClient(smart_transport, unit_id=unit_id)


def create_tcp_client(  # noqa: PLR0913
    host: str,
    port: int = DEFAULT_TCP_PORT,
    *,
    unit_id: int = DEFAULT_UNIT_ID,
    timeout: int = DEFAULT_TIMEOUT,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolarClient connected via TCP."""
    transport = AsyncTcpTransport(host, port, timeout=timeout)
    return create_client(
        transport,
        unit_id=unit_id,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )


def create_scan_tcp_client(  # noqa: PLR0913
    host: str,
    port: int = DEFAULT_TCP_PORT,
    *,
    unit_id: int = DEFAULT_UNIT_ID,
    timeout: int = DEFAULT_SCAN_TIMEOUT,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolarClient optimized for TCP device scanning."""
    transport = AsyncTcpTransport(host, port, timeout=timeout)
    return create_scan_client(
        transport,
        unit_id=unit_id,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )


def create_rtu_client(
    port: str,
    *,
    baudrate: int = DEFAULT_BAUDRATE,
    unit_id: int = DEFAULT_UNIT_ID,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolarClient connected via RTU."""
    transport = AsyncRtuTransport(port, baudrate=baudrate)
    return create_client(
        transport,
        unit_id=unit_id,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )


def create_scan_rtu_client(
    port: str,
    *,
    baudrate: int = DEFAULT_BAUDRATE,
    unit_id: int = DEFAULT_UNIT_ID,
    wait_after_connect: float = DEFAULT_WAIT_AFTER_CONNECT,
    wait_between_requests: float = DEFAULT_COOLDOWN_TIME,
    consecutive_timeouts_before_reconnect: int = DEFAULT_MAX_CONSECUTIVE_TIMEOUTS,
) -> AsyncHuaweiSolarClient:
    """Create an AsyncHuaweiSolarClient optimized for RTU device scanning."""
    transport = AsyncRtuTransport(port, baudrate=baudrate)
    return create_scan_client(
        transport,
        unit_id=unit_id,
        wait_after_connect=wait_after_connect,
        wait_between_requests=wait_between_requests,
        consecutive_timeouts_before_reconnect=consecutive_timeouts_before_reconnect,
    )
