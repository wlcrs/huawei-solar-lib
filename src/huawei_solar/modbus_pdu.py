"""Custom PDU classes for tmodbus."""

import hmac
import logging
import secrets
import struct
from dataclasses import dataclass, field
from hashlib import sha256

from tmodbus.exceptions import (
    FunctionCodeError,
    InvalidResponseError,
    ModbusResponseError,
    register_custom_exception,
)
from tmodbus.pdu import (
    BaseSubFunctionClientPDU,
    register_pdu_class,
)
from tmodbus.pdu.device import (
    ConformityLevel,
    ReadDeviceIdentificationPDU,
    ReadDeviceIdentificationResponse,
)

RECONNECT_DELAY = 1000  # in milliseconds
WAIT_ON_CONNECT = 1500  # in milliseconds

_LOGGER = logging.getLogger(__name__)


# Register custom Huawei Modbus PDUs
@dataclass(frozen=True)
class LoginRequestChallengePDU(BaseSubFunctionClientPDU[bytes]):
    """Modbus PDU to request a login challenge."""

    function_code = 0x41
    sub_function_code = 0x24
    rtu_byte_count_pos = 3

    def encode_request(self) -> bytes:
        """Encode LoginRequestChallengePDU."""
        data_length = 1
        value = 0
        return struct.pack(">BBBB", self.function_code, self.sub_function_code, data_length, value)

    def decode_response(self, response: bytes) -> bytes:
        """Decode LoginRequestChallengePDU response."""
        response_header_struct = struct.Struct(">BBB")
        (function_code, sub_function_code, response_content_length) = response_header_struct.unpack_from(response, 0)

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = (
                f"Unexpected sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            )
            raise ValueError(msg)

        expected_response_content_length = 17
        if expected_response_content_length != response_content_length:
            msg = (
                f"Invalid response content length length: expected {expected_response_content_length}, "
                f"received {response_content_length}"
            )
            raise ValueError(msg)

        inverter_challenge_length = 16
        return response[response_header_struct.size : response_header_struct.size + inverter_challenge_length]


register_pdu_class(LoginRequestChallengePDU)


def _compute_digest(password: bytes, seed: bytes) -> bytes:
    hashed_password = sha256(password).digest()

    return hmac.digest(key=hashed_password, msg=seed, digest=sha256)


@dataclass(frozen=True)
class LoginPDU(BaseSubFunctionClientPDU[bool]):
    """Login PDU."""

    function_code = 0x41
    sub_function_code = 0x25
    rtu_byte_count_pos = 3

    username: str
    password: str
    inverter_challenge: bytes

    client_challenge: bytes = field(default_factory=lambda: secrets.token_bytes(16))

    def encode_request(self) -> bytes:
        """Encode the login request."""
        encoded_username = self.username.encode("utf-8")
        hashed_password = _compute_digest(
            self.password.encode("utf-8"),
            self.inverter_challenge,
        )

        total_length = len(self.client_challenge) + 1 + len(encoded_username) + 1 + len(hashed_password)

        return bytes(
            [
                self.function_code,
                self.sub_function_code,
                total_length,
                *self.client_challenge,
                len(encoded_username),
                *encoded_username,
                len(hashed_password),
                *hashed_password,
            ],
        )

    def decode_response(self, response: bytes) -> bool:
        """Decode LoginPDU response and check the returned MAC."""
        response_header_struct = struct.Struct(">BBB?B")
        (
            function_code,
            sub_function_code,
            _response_content_length,
            failure,
            inverter_mac_response_length,
        ) = response_header_struct.unpack_from(response, 0)

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = f"Invalid sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            raise ValueError(msg)

        if failure:
            return False

        inverter_mac_response = response[
            response_header_struct.size : response_header_struct.size + inverter_mac_response_length
        ]

        if _compute_digest(self.password.encode("utf-8"), self.client_challenge) != inverter_mac_response:
            msg = "Inverter response contains an invalid challenge answer. This could indicate a MitM-attack!"
            raise ValueError(msg)

        return True


register_pdu_class(LoginPDU)


# The customised data of a start response holds 4 reserved bytes, then (tag u8, length u8, value) TLVs
# (FusionSolar ModbusDownloadFile.procTag).
START_UPLOAD_RESERVED_LENGTH = 4
START_UPLOAD_TAG_FRAME_LENGTH = 0x60
START_UPLOAD_TAG_PREPARE_PROGRESS = 0x62
FILE_PREPARED_PROGRESS = 100


@dataclass(frozen=True, slots=True)
class StartFileUpload:
    """Contents of StartFileUpload response."""

    file_length: int
    data_frame_length: int
    prepare_progress: int | None
    frame_length_override: int | None
    unknown_tlvs: dict[int, bytes] = field(default_factory=dict)

    @property
    def is_preparing(self) -> bool:
        """Return True when the device is still preparing the file: its length is not valid yet."""
        return self.prepare_progress is not None and self.prepare_progress < FILE_PREPARED_PROGRESS


@dataclass(frozen=True)
class StartFileUploadPDU(BaseSubFunctionClientPDU[StartFileUpload]):
    """Modbus file upload request."""

    function_code = 0x41
    sub_function_code = 0x05

    file_type: int
    customised_data: bytes = field(default_factory=bytes)

    @staticmethod
    def _parse_start_upload_customised_data(data: bytes) -> tuple[int | None, int | None, dict[int, bytes]]:
        """Extract known values and retain unknown TLVs after the four reserved bytes."""
        prepare_progress = None
        frame_length_override = None
        unknown_tlvs = {}
        offset = START_UPLOAD_RESERVED_LENGTH
        while offset + 2 <= len(data):
            tag, length = data[offset], data[offset + 1]
            offset += 2
            value = data[offset : offset + length]
            if offset + length > len(data):
                _LOGGER.debug("Truncated TLV %#04x in start response: %s", tag, data.hex(" "))

            if tag == START_UPLOAD_TAG_PREPARE_PROGRESS:
                prepare_progress = value[0] if value else None
            elif tag == START_UPLOAD_TAG_FRAME_LENGTH:
                frame_length_override = int.from_bytes(value[:4]) if value else None
            else:
                unknown_tlvs[tag] = value

            offset += length

        return prepare_progress, frame_length_override, unknown_tlvs

    def encode_request(self) -> bytes:
        """Encode request."""
        data_length = 1 + len(self.customised_data)
        return (
            struct.pack(">BBBB", self.function_code, self.sub_function_code, data_length, self.file_type)
            + self.customised_data
        )

    def decode_response(self, response: bytes) -> StartFileUpload:
        """Decode response."""
        response_header_struct = struct.Struct(">BBBBLB")
        (
            function_code,
            sub_function_code,
            data_length,
            file_type,
            file_length,
            data_frame_length,
        ) = response_header_struct.unpack_from(response, 0)

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = f"Invalid sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            raise ValueError(msg)

        customised_data = response[response_header_struct.size :]
        expected_data_length = struct.calcsize(">BLB") + len(customised_data)

        if data_length != expected_data_length:
            msg = f"Invalid data length: expected {expected_data_length}, received {data_length}"
            raise ValueError(msg)

        if file_type != self.file_type:
            msg = f"Invalid file type: expected {self.file_type:02x}, received {file_type:02x}"
            raise ValueError(msg)

        prepare_progress, frame_length_override, unknown_tlvs = self._parse_start_upload_customised_data(
            customised_data,
        )
        return StartFileUpload(
            file_length=file_length,
            data_frame_length=data_frame_length,
            prepare_progress=prepare_progress,
            frame_length_override=frame_length_override,
            unknown_tlvs=unknown_tlvs,
        )


register_pdu_class(StartFileUploadPDU)


@dataclass(frozen=True, slots=True)
class UploadFileFrame:
    """Represents a frame of file data."""

    frame_no: int
    frame_data: bytes


@dataclass(frozen=True)
class UploadFileFramePDU(BaseSubFunctionClientPDU[UploadFileFrame]):
    """Modbus Request for (a part of) a file."""

    function_code = 0x41
    rtu_byte_count_pos = 3

    sub_function_code = 0x06

    file_type: int
    frame_no: int

    def encode_request(self) -> bytes:
        """Encode UploadFileFramePDU."""
        data_length = 3
        return struct.pack(
            ">BBBBH",
            self.function_code,
            self.sub_function_code,
            data_length,
            self.file_type,
            self.frame_no,
        )

    def decode_response(self, response: bytes) -> UploadFileFrame:
        """Decode UploadPDU response."""
        response_header_struct = struct.Struct(">BBBBH")
        (
            function_code,
            sub_function_code,
            data_length,
            file_type,
            frame_no,
        ) = response_header_struct.unpack_from(response, 0)

        frame_data = response[response_header_struct.size :]

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = f"Invalid sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            raise ValueError(msg)

        expected_data_length = struct.calcsize(">BH") + len(frame_data)
        if data_length != expected_data_length:
            msg = f"Invalid data length: expected {expected_data_length}, received {data_length}"
            raise ValueError(msg)

        if file_type != self.file_type:
            msg = f"Invalid file type: expected {self.file_type:02x}, received {file_type:02x}"
            raise ValueError(msg)

        return UploadFileFrame(frame_no=frame_no, frame_data=frame_data)


register_pdu_class(UploadFileFramePDU)


@dataclass(frozen=True)
class CompleteUploadPDU(BaseSubFunctionClientPDU[int]):
    """Modbus Request to complete a file upload.

    Returns the file CRC value.
    """

    function_code = 0x41
    rtu_byte_count_pos = 3

    sub_function_code = 0x0C

    file_type: int

    def encode_request(self) -> bytes:
        """Encode CompleteUploadModbusRequest."""
        data_length = 1
        return struct.pack(">BBBB", self.function_code, self.sub_function_code, data_length, self.file_type)

    def decode_response(self, response: bytes) -> int:
        """Decode CompleteUploadModbusResponse."""
        file_crc: int
        function_code, sub_function_code, data_length, file_type, file_crc = struct.unpack(">BBBBH", response)

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = f"Invalid sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            raise ValueError(msg)

        expected_data_length = 3
        if data_length != expected_data_length:
            msg = f"Invalid data length: expected {expected_data_length}, received {data_length}"
            raise ValueError(msg)

        if file_type != self.file_type:
            msg = f"Invalid file type: expected {self.file_type:02x}, received {file_type:02x}"
            raise ValueError(msg)

        return file_crc


register_pdu_class(CompleteUploadPDU)


@dataclass(frozen=True, slots=True)
class PerformanceDataFrame:
    """One page of historical performance data."""

    frame_index: int
    request_type: int
    more: bool
    segment_count: int
    payload: bytes


@dataclass(frozen=True)
class PerformanceDataPDU(BaseSubFunctionClientPDU[PerformanceDataFrame]):
    """Request a page of historical performance data."""

    function_code = 0x41
    sub_function_code = 0x36
    # The byte count is at RTU ADU offset 3 because the unit ID precedes the PDU.
    # tmodbus frames this via the inherited get_expected_response_data_length,
    # which receives data starting at the sub-function and reads the count at data[1].
    rtu_byte_count_pos = 3

    frame_index: int
    request_type: int
    start_time: int
    end_time: int

    def encode_request(self) -> bytes:
        """Encode the frame index, request type and time range."""
        data_length = 10
        return struct.pack(
            ">BBBBBII",
            self.function_code,
            self.sub_function_code,
            data_length,
            self.frame_index,
            self.request_type,
            self.start_time,
            self.end_time,
        )

    def decode_response(self, response: bytes) -> PerformanceDataFrame:
        """Validate the response header and extract the segment payload."""
        header = struct.Struct(">BBBBBB")
        if len(response) < header.size:
            msg = "Incomplete performance data response header"
            raise ValueError(msg)

        function_code, sub_function_code, data_length, frame_index, request_type, flags = header.unpack_from(response)

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:02x}, received {function_code:02x}"
            raise ValueError(msg)

        if sub_function_code != self.sub_function_code:
            msg = f"Invalid sub function code: expected {self.sub_function_code:02x}, received {sub_function_code:02x}"
            raise ValueError(msg)

        expected_data_length = len(response) - 3  # Count only bytes following the length byte.
        if data_length != expected_data_length:
            msg = f"Invalid data length: expected {expected_data_length}, received {data_length}"
            raise ValueError(msg)

        if frame_index != self.frame_index:
            msg = f"Invalid frame index: expected {self.frame_index}, received {frame_index}"
            raise ValueError(msg)

        if request_type != self.request_type:
            msg = f"Invalid request type: expected {self.request_type}, received {request_type}"
            raise ValueError(msg)

        return PerformanceDataFrame(
            frame_index=frame_index,
            request_type=request_type,
            more=bool(flags & 0x80),
            segment_count=flags & 0x3F,
            payload=response[header.size :],
        )


register_pdu_class(PerformanceDataPDU)


class PermissionDeniedError(ModbusResponseError):
    """Permission Denied exception.

    Raised when the device returns a permission denied error.
    """

    error_code = 0x80


register_custom_exception(PermissionDeniedError)


@dataclass(frozen=True)
class HuaweiReadDeviceIdentificationPDU(ReadDeviceIdentificationPDU):
    """Huawei-compatible ReadDeviceIdentificationPDU.

    Allows streaming responses where the device reports the total number of objects
    in number_of_objects instead of the number of objects present in each reply (e.g. Huawei EMMA).
    """

    def decode_response(self, response: bytes) -> ReadDeviceIdentificationResponse:
        """Decode Device Identifier PDU response without strictly enforcing parsed_objects == number_of_objects."""
        response_header_struct = struct.Struct(">BBBBBBB")
        try:
            (
                function_code,
                sub_function_code,
                device_id_code,
                conformity_level,
                more,
                next_object_id,
                number_of_objects,
            ) = response_header_struct.unpack_from(response, 0)
        except struct.error as e:
            msg = "Response too short for a Read Device Identification header"
            raise InvalidResponseError(msg, response_bytes=response) from e

        if function_code != self.function_code:
            msg = f"Invalid function code: expected {self.function_code:#04x}, received {function_code:#04x}"
            raise FunctionCodeError(msg, response_bytes=response)

        if sub_function_code != self.sub_function_code:
            msg = (
                f"Invalid sub function code: expected {self.sub_function_code:#04x}, received {sub_function_code:#04x}"
            )
            raise FunctionCodeError(msg, response_bytes=response)

        if more not in (0x00, 0xFF):
            msg = f"Invalid 'more' value: {more:#04x}"
            raise InvalidResponseError(msg, response_bytes=response)

        try:
            conformity = ConformityLevel(conformity_level)
        except ValueError as e:
            msg = f"Invalid conformity level: {conformity_level:#04x}"
            raise InvalidResponseError(msg, response_bytes=response) from e

        objects: dict[int, bytes] = {}
        offset = response_header_struct.size
        while offset < len(response):
            try:
                obj_id, obj_length = struct.unpack_from(">BB", response, offset)
            except struct.error as e:
                msg = "Truncated object header in Read Device Identification response"
                raise InvalidResponseError(msg, response_bytes=response) from e
            offset += 2
            if offset + obj_length > len(response):
                msg = "Truncated object value in Read Device Identification response"
                raise InvalidResponseError(msg, response_bytes=response)
            objects[obj_id] = response[offset : offset + obj_length]
            offset += obj_length

        if offset != len(response):
            _LOGGER.warning("Response has %d extra bytes", len(response) - offset)

        return ReadDeviceIdentificationResponse(
            device_id_code=device_id_code,
            conformity_level=conformity,
            more=bool(more),
            next_object_id=next_object_id,
            number_of_objects=number_of_objects,
            objects=objects,
        )
