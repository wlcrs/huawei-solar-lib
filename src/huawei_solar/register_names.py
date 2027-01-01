"""Register names from the Huawei inverter."""

from typing import NewType

RegisterName = NewType("RegisterName", str)

MODEL_NAME = RegisterName("model_name")
SERIAL_NUMBER = RegisterName("serial_number")
PN = RegisterName("pn")
FIRMWARE_VERSION = RegisterName("firmware_version")
SOFTWARE_VERSION = RegisterName("software_version")
PROTOCOL_VERSION_MODBUS = RegisterName("protocol_version_modbus")
MODEL_ID = RegisterName("model_id")
NB_PV_STRINGS = RegisterName("nb_pv_strings")
NB_MPP_TRACKS = RegisterName("nb_mpp_tracks")
RATED_POWER = RegisterName("rated_power")
P_MAX = RegisterName("P_max")
S_MAX = RegisterName("S_max")
Q_MAX_OUT = RegisterName("Q_max_out")
Q_MAX_IN = RegisterName("Q_max_in")
P_MAX_REAL = RegisterName("P_max_real")
S_MAX_REAL = RegisterName("S_max_real")
PRODUCT_SALES_AREA = RegisterName("product_sales_area")
PRODUCT_SOFTWARE_NUMBER = RegisterName("product_software_number")
PRODUCT_SOFTWARE_VERSION_NUMBER = RegisterName("product_software_version_number")
GRID_STANDARD_CODE_PROTOCOL_VERSION = RegisterName("grid_standard_code_protocol_version")
UNIQUE_ID_OF_THE_SOFTWARE = RegisterName("unique_id_of_the_software")
NUMBER_OF_PACKAGES_TO_BE_UPGRADED = RegisterName("number_of_packages_to_be_upgraded")
HARDWARE_FUNCTIONAL_UNIT_CONF_ID = RegisterName("hardware_functional_unit_conf_id")
SUBDEVICE_SUPPORT_FLAG = RegisterName("subdevice_support_flag")
SUBDEVICE_IN_POSITION_FLAG = RegisterName("subdevice_in_position_flag")
FEATURE_MASK_1 = RegisterName("feature_mask_1")
FEATURE_MASK_2 = RegisterName("feature_mask_2")
FEATURE_MASK_3 = RegisterName("feature_mask_3")
FEATURE_MASK_4 = RegisterName("feature_mask_4")
FEATURE_MASK_30283 = RegisterName("feature_mask_30283")
FEATURE_MASK_30306 = RegisterName("feature_mask_30306")
FEATURE_MASK_30308 = RegisterName("feature_mask_30308")
FEATURE_MASK_30309 = RegisterName("feature_mask_30309")
FEATURE_MASK_30310 = RegisterName("feature_mask_30310")
FEATURE_MASK_30315 = RegisterName("feature_mask_30315")
FEATURE_MASK_30316 = RegisterName("feature_mask_30316")
FEATURE_MASK_30320 = RegisterName("feature_mask_30320")
FEATURE_MASK_30341 = RegisterName("feature_mask_30341")
"""Feature mask 30341; bit 12 (FeatureMask30341.PARAMETER_LOCK) puts PARAMETER_LOCK_FLAGS in force."""
FEATURE_MASK_30342 = RegisterName("feature_mask_30342")
FEATURE_MASK_30343 = RegisterName("feature_mask_30343")
"""Feature mask 30343; bit 5 (FeatureMask30343.TOU_DISCHARGE_TO_GRID_AND_LOAD) gates TOU flag 2."""
FEATURE_MASK_30350 = RegisterName("feature_mask_30350")
PARAMETER_LOCK_FLAGS = RegisterName("parameter_lock_flags")
"""Inverter settings that an energy manager (EMMA) holds (see ParameterLockFlags).

They only apply while FeatureMask30341.PARAMETER_LOCK is set in FEATURE_MASK_30341: the FusionSolar app then shows
these settings read-only and points to the energy manager. Read-only: the energy manager writes it.
"""
REALTIME_MAX_ACTIVE_CAPABILITY = RegisterName("realtime_max_active_capability")
REALTIME_MAX_INDUCTIVE_REACTIVE_CAPACITY = RegisterName("realtime_max_inductive_reactive_capacity")
OFFERING_NAME_OF_SOUTHBOUND_DEVICE_1 = RegisterName("offering_name_of_southbound_device_1")
OFFERING_NAME_OF_SOUTHBOUND_DEVICE_2 = RegisterName("offering_name_of_southbound_device_2")
OFFERING_NAME_OF_SOUTHBOUND_DEVICE_3 = RegisterName("offering_name_of_southbound_device_3")
HARDWARE_VERSION = RegisterName("hardware_version")
MONITORING_BOARD_SN = RegisterName("monitoring_board_sn")
MONITORING_SOFTWARE_VERSION = RegisterName("monitoring_software_version")
MASTER_DSP_VERSION = RegisterName("master_dsp_version")
SLAVE_DSP_VERSION = RegisterName("slave_dsp_version")
CPLD_VERSION = RegisterName("cpld_version")
AFCI_VERSION = RegisterName("afci_version")
BUILTIN_PID_VERSION = RegisterName("builtin_pid_version")
DC_MBUS_VERSION = RegisterName("dc_mbus_version")
EL_MODULE_VERSION = RegisterName("el_module_version")
AFCI_2_VERSION = RegisterName("afci_2_version")
REGKEY = RegisterName("regkey")
STATE_1 = RegisterName("state_1")
STATE_2 = RegisterName("state_2")
STATE_3 = RegisterName("state_3")
ALARM_1 = RegisterName("alarm_1")
ALARM_2 = RegisterName("alarm_2")
ALARM_3 = RegisterName("alarm_3")
CAPBANK_RUNNING_TIME = RegisterName("capbank_running_time")
INTERNAL_FAN_1_RUNNING_TIME = RegisterName("internal_fan_1_running_time")
INV_MODULE_A_TEMP = RegisterName("inv_module_a_temp")
INV_MODULE_B_TEMP = RegisterName("inv_module_b_temp")
INV_MODULE_C_TEMP = RegisterName("inv_module_c_temp")
ANTI_REVERSE_MODULE_1_TEMP = RegisterName("anti_reverse_module_1_temp")
ANTI_REVERSE_MODULE_2_TEMP = RegisterName("anti_reverse_module_2_temp")
OUTPUT_BOARD_RELAY_AMBIENT_TEMP_MAX = RegisterName("output_board_relay_ambient_temp_max")
DC_TERMINAL_1_2_MAX_TEMP = RegisterName("dc_terminal_1_2_max_temp")
AC_TERMINAL_1_2_3_MAX_TEMP = RegisterName("ac_terminal_1_2_3_max_temp")
PHASE_A_DC_COMPONENT_DCI = RegisterName("phase_a_dc_component_dci")
PHASE_B_DC_COMPONENT_DCI = RegisterName("phase_b_dc_component_dci")
PHASE_C_DC_COMPONENT_DCI = RegisterName("phase_c_dc_component_dci")
LEAKAGE_CURRENT_RCD = RegisterName("leakage_current_rcd")
POSITIVE_BUS_VOLTAGE = RegisterName("positive_bus_voltage")
NEGATIVE_BUS_VOLTAGE = RegisterName("negative_bus_voltage")
BUS_NEGATIVE_VOLTAGE_TO_GROUND = RegisterName("bus_negative_voltage_to_ground")
PV_01_VOLTAGE = RegisterName("pv_01_voltage")
PV_01_CURRENT = RegisterName("pv_01_current")
PV_02_VOLTAGE = RegisterName("pv_02_voltage")
PV_02_CURRENT = RegisterName("pv_02_current")
PV_03_VOLTAGE = RegisterName("pv_03_voltage")
PV_03_CURRENT = RegisterName("pv_03_current")
PV_04_VOLTAGE = RegisterName("pv_04_voltage")
PV_04_CURRENT = RegisterName("pv_04_current")
PV_05_VOLTAGE = RegisterName("pv_05_voltage")
PV_05_CURRENT = RegisterName("pv_05_current")
PV_06_VOLTAGE = RegisterName("pv_06_voltage")
PV_06_CURRENT = RegisterName("pv_06_current")
PV_07_VOLTAGE = RegisterName("pv_07_voltage")
PV_07_CURRENT = RegisterName("pv_07_current")
PV_08_VOLTAGE = RegisterName("pv_08_voltage")
PV_08_CURRENT = RegisterName("pv_08_current")
PV_09_VOLTAGE = RegisterName("pv_09_voltage")
PV_09_CURRENT = RegisterName("pv_09_current")
PV_10_VOLTAGE = RegisterName("pv_10_voltage")
PV_10_CURRENT = RegisterName("pv_10_current")
PV_11_VOLTAGE = RegisterName("pv_11_voltage")
PV_11_CURRENT = RegisterName("pv_11_current")
PV_12_VOLTAGE = RegisterName("pv_12_voltage")
PV_12_CURRENT = RegisterName("pv_12_current")
PV_13_VOLTAGE = RegisterName("pv_13_voltage")
PV_13_CURRENT = RegisterName("pv_13_current")
PV_14_VOLTAGE = RegisterName("pv_14_voltage")
PV_14_CURRENT = RegisterName("pv_14_current")
PV_15_VOLTAGE = RegisterName("pv_15_voltage")
PV_15_CURRENT = RegisterName("pv_15_current")
PV_16_VOLTAGE = RegisterName("pv_16_voltage")
PV_16_CURRENT = RegisterName("pv_16_current")
PV_17_VOLTAGE = RegisterName("pv_17_voltage")
PV_17_CURRENT = RegisterName("pv_17_current")
PV_18_VOLTAGE = RegisterName("pv_18_voltage")
PV_18_CURRENT = RegisterName("pv_18_current")
PV_19_VOLTAGE = RegisterName("pv_19_voltage")
PV_19_CURRENT = RegisterName("pv_19_current")
PV_20_VOLTAGE = RegisterName("pv_20_voltage")
PV_20_CURRENT = RegisterName("pv_20_current")
PV_21_VOLTAGE = RegisterName("pv_21_voltage")
PV_21_CURRENT = RegisterName("pv_21_current")
PV_22_VOLTAGE = RegisterName("pv_22_voltage")
PV_22_CURRENT = RegisterName("pv_22_current")
PV_23_VOLTAGE = RegisterName("pv_23_voltage")
PV_23_CURRENT = RegisterName("pv_23_current")
PV_24_VOLTAGE = RegisterName("pv_24_voltage")
PV_24_CURRENT = RegisterName("pv_24_current")
INPUT_POWER = RegisterName("input_power")
GRID_VOLTAGE = RegisterName("grid_voltage")
LINE_VOLTAGE_A_B = RegisterName("line_voltage_A_B")
LINE_VOLTAGE_B_C = RegisterName("line_voltage_B_C")
LINE_VOLTAGE_C_A = RegisterName("line_voltage_C_A")
PHASE_A_VOLTAGE = RegisterName("phase_A_voltage")
PHASE_B_VOLTAGE = RegisterName("phase_B_voltage")
PHASE_C_VOLTAGE = RegisterName("phase_C_voltage")
GRID_CURRENT = RegisterName("grid_current")
PHASE_A_CURRENT = RegisterName("phase_A_current")
PHASE_B_CURRENT = RegisterName("phase_B_current")
PHASE_C_CURRENT = RegisterName("phase_C_current")
DAY_ACTIVE_POWER_PEAK = RegisterName("day_active_power_peak")
ACTIVE_POWER = RegisterName("active_power")
REACTIVE_POWER = RegisterName("reactive_power")
POWER_FACTOR = RegisterName("power_factor")
GRID_FREQUENCY = RegisterName("grid_frequency")
EFFICIENCY = RegisterName("efficiency")
INTERNAL_TEMPERATURE = RegisterName("internal_temperature")
INSULATION_RESISTANCE = RegisterName("insulation_resistance")
DEVICE_STATUS = RegisterName("device_status")
FAULT_CODE = RegisterName("fault_code")
STARTUP_TIME = RegisterName("startup_time")
SHUTDOWN_TIME = RegisterName("shutdown_time")
ACTIVE_POWER_FAST = RegisterName("active_power_fast")
ACCUMULATED_YIELD_ENERGY = RegisterName("accumulated_yield_energy")
TOTAL_DC_INPUT_POWER = RegisterName("total_dc_input_power")
CURRENT_ELECTRICITY_GENERATION_STATISTICS_TIME = RegisterName("current_electricity_generation_statistics_time")
HOURLY_YIELD_ENERGY = RegisterName("hourly_yield_energy")
DAILY_YIELD_ENERGY = RegisterName("daily_yield_energy")
MONTHLY_YIELD_ENERGY = RegisterName("monthly_yield_energy")
YEARLY_YIELD_ENERGY = RegisterName("yearly_yield_energy")
LATEST_ACTIVE_ALARM_SN = RegisterName("latest_active_alarm_sn")
LATEST_HISTORICAL_ALARM_SN = RegisterName("latest_historical_alarm_sn")
TOTAL_BUS_VOLTAGE = RegisterName("total_bus_voltage")
MAX_PV_VOLTAGE = RegisterName("max_pv_voltage")
MIN_PV_VOLTAGE = RegisterName("min_pv_voltage")
AVERAGE_PV_NEGATIVE_VOLTAGE_TO_GROUND = RegisterName("average_pv_negative_voltage_to_ground")
MIN_PV_NEGATIVE_VOLTAGE_TO_GROUND = RegisterName("min_pv_negative_voltage_to_ground")
MAX_PV_NEGATIVE_VOLTAGE_TO_GROUND = RegisterName("max_pv_negative_voltage_to_ground")
INVERTER_TO_PE_VOLTAGE_TOLERANCE = RegisterName("inverter_to_pe_voltage_tolerance")
ISO_FEATURE_INFORMATION = RegisterName("iso_feature_information")
BUILTIN_PID_RUNNING_STATUS = RegisterName("builtin_pid_running_status")
PV_NEGATIVE_VOLTAGE_TO_GROUND = RegisterName("pv_negative_voltage_to_ground")
CUMULATIVE_DC_ENERGY_YIELD_MPPT1 = RegisterName("cumulative_dc_energy_yield_mppt1")
CUMULATIVE_DC_ENERGY_YIELD_MPPT2 = RegisterName("cumulative_dc_energy_yield_mppt2")
CUMULATIVE_DC_ENERGY_YIELD_MPPT3 = RegisterName("cumulative_dc_energy_yield_mppt3")
CUMULATIVE_DC_ENERGY_YIELD_MPPT4 = RegisterName("cumulative_dc_energy_yield_mppt4")
CUMULATIVE_DC_ENERGY_YIELD_MPPT5 = RegisterName("cumulative_dc_energy_yield_mppt5")
CUMULATIVE_DC_ENERGY_YIELD_MPPT6 = RegisterName("cumulative_dc_energy_yield_mppt6")
CUMULATIVE_DC_ENERGY_YIELD_MPPT7 = RegisterName("cumulative_dc_energy_yield_mppt7")
CUMULATIVE_DC_ENERGY_YIELD_MPPT8 = RegisterName("cumulative_dc_energy_yield_mppt8")
CUMULATIVE_DC_ENERGY_YIELD_MPPT9 = RegisterName("cumulative_dc_energy_yield_mppt9")
CUMULATIVE_DC_ENERGY_YIELD_MPPT10 = RegisterName("cumulative_dc_energy_yield_mppt10")
STORAGE_UNIT_1_RUNNING_STATUS = RegisterName("storage_unit_1_running_status")
STORAGE_UNIT_1_CHARGE_DISCHARGE_POWER = RegisterName("storage_unit_1_charge_discharge_power")
STORAGE_UNIT_1_BUS_VOLTAGE = RegisterName("storage_unit_1_bus_voltage")
STORAGE_UNIT_1_STATE_OF_CAPACITY = RegisterName("storage_unit_1_state_of_capacity")
STORAGE_UNIT_1_STATE_OF_HEALTH = RegisterName("storage_unit_1_state_of_health")
STORAGE_UNIT_1_WORKING_MODE_B = RegisterName("storage_unit_1_working_mode_b")
STORAGE_UNIT_1_RATED_CHARGE_POWER = RegisterName("storage_unit_1_rated_charge_power")
STORAGE_UNIT_1_RATED_DISCHARGE_POWER = RegisterName("storage_unit_1_rated_discharge_power")
STORAGE_UNIT_1_FAULT_ID = RegisterName("storage_unit_1_fault_id")
STORAGE_UNIT_1_CURRENT_DAY_CHARGE_CAPACITY = RegisterName("storage_unit_1_current_day_charge_capacity")
STORAGE_UNIT_1_CURRENT_DAY_DISCHARGE_CAPACITY = RegisterName("storage_unit_1_current_day_discharge_capacity")
STORAGE_UNIT_1_BUS_CURRENT = RegisterName("storage_unit_1_bus_current")
STORAGE_UNIT_1_BATTERY_TEMPERATURE = RegisterName("storage_unit_1_battery_temperature")
STORAGE_UNIT_1_REMAINING_CHARGE_DIS_CHARGE_TIME = RegisterName("storage_unit_1_remaining_charge_dis_charge_time")
STORAGE_UNIT_1_DCDC_VERSION = RegisterName("storage_unit_1_dcdc_version")
STORAGE_UNIT_1_BMS_VERSION = RegisterName("storage_unit_1_bms_version")
STORAGE_MAXIMUM_CHARGE_POWER = RegisterName("storage_maximum_charge_power")
STORAGE_MAXIMUM_DISCHARGE_POWER = RegisterName("storage_maximum_discharge_power")
STORAGE_UNIT_1_SERIAL_NUMBER = RegisterName("storage_unit_1_serial_number")
STORAGE_UNIT_1_TOTAL_CHARGE = RegisterName("storage_unit_1_total_charge")
STORAGE_UNIT_1_TOTAL_DISCHARGE = RegisterName("storage_unit_1_total_discharge")
METER_STATUS = RegisterName("meter_status")
GRID_A_VOLTAGE = RegisterName("grid_A_voltage")
GRID_B_VOLTAGE = RegisterName("grid_B_voltage")
GRID_C_VOLTAGE = RegisterName("grid_C_voltage")
ACTIVE_GRID_A_CURRENT = RegisterName("active_grid_A_current")
ACTIVE_GRID_B_CURRENT = RegisterName("active_grid_B_current")
ACTIVE_GRID_C_CURRENT = RegisterName("active_grid_C_current")
POWER_METER_ACTIVE_POWER = RegisterName("power_meter_active_power")
POWER_METER_REACTIVE_POWER = RegisterName("power_meter_reactive_power")
ACTIVE_GRID_POWER_FACTOR = RegisterName("active_grid_power_factor")
ACTIVE_GRID_FREQUENCY = RegisterName("active_grid_frequency")
GRID_EXPORTED_ENERGY = RegisterName("grid_exported_energy")
GRID_ACCUMULATED_ENERGY = RegisterName("grid_accumulated_energy")
GRID_ACCUMULATED_REACTIVE_POWER = RegisterName("grid_accumulated_reactive_power")
METER_TYPE = RegisterName("meter_type")
ACTIVE_GRID_A_B_VOLTAGE = RegisterName("active_grid_A_B_voltage")
ACTIVE_GRID_B_C_VOLTAGE = RegisterName("active_grid_B_C_voltage")
ACTIVE_GRID_C_A_VOLTAGE = RegisterName("active_grid_C_A_voltage")
ACTIVE_GRID_A_POWER = RegisterName("active_grid_A_power")
ACTIVE_GRID_B_POWER = RegisterName("active_grid_B_power")
ACTIVE_GRID_C_POWER = RegisterName("active_grid_C_power")
NB_OPTIMIZERS = RegisterName("nb_optimizers")
METER_TYPE_CHECK = RegisterName("meter_type_check")
NB_ONLINE_OPTIMIZERS = RegisterName("nb_online_optimizers")
STORAGE_UNIT_2_SERIAL_NUMBER = RegisterName("storage_unit_2_serial_number")
STORAGE_UNIT_2_STATE_OF_CAPACITY = RegisterName("storage_unit_2_state_of_capacity")
STORAGE_UNIT_2_RUNNING_STATUS = RegisterName("storage_unit_2_running_status")
STORAGE_UNIT_2_CHARGE_DISCHARGE_POWER = RegisterName("storage_unit_2_charge_discharge_power")
STORAGE_UNIT_2_CURRENT_DAY_CHARGE_CAPACITY = RegisterName("storage_unit_2_current_day_charge_capacity")
STORAGE_UNIT_2_CURRENT_DAY_DISCHARGE_CAPACITY = RegisterName("storage_unit_2_current_day_discharge_capacity")
STORAGE_UNIT_2_BUS_VOLTAGE = RegisterName("storage_unit_2_bus_voltage")
STORAGE_UNIT_2_BUS_CURRENT = RegisterName("storage_unit_2_bus_current")
STORAGE_UNIT_2_BATTERY_TEMPERATURE = RegisterName("storage_unit_2_battery_temperature")
STORAGE_UNIT_2_TOTAL_CHARGE = RegisterName("storage_unit_2_total_charge")
STORAGE_UNIT_2_TOTAL_DISCHARGE = RegisterName("storage_unit_2_total_discharge")
STORAGE_RATED_CAPACITY = RegisterName("storage_rated_capacity")
STORAGE_STATE_OF_CAPACITY = RegisterName("storage_state_of_capacity")
STORAGE_RUNNING_STATUS = RegisterName("storage_running_status")
STORAGE_BUS_VOLTAGE = RegisterName("storage_bus_voltage")
STORAGE_BUS_CURRENT = RegisterName("storage_bus_current")
STORAGE_CHARGE_DISCHARGE_POWER = RegisterName("storage_charge_discharge_power")
STORAGE_TOTAL_CHARGE = RegisterName("storage_total_charge")
STORAGE_TOTAL_DISCHARGE = RegisterName("storage_total_discharge")
STORAGE_CURRENT_DAY_CHARGE_CAPACITY = RegisterName("storage_current_day_charge_capacity")
STORAGE_CURRENT_DAY_DISCHARGE_CAPACITY = RegisterName("storage_current_day_discharge_capacity")
STORAGE_UNIT_2_SOFTWARE_VERSION = RegisterName("storage_unit_2_software_version")
STORAGE_UNIT_1_SOFTWARE_VERSION = RegisterName("storage_unit_1_software_version")
STORAGE_UNIT_1_BATTERY_PACK_1_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_1_battery_pack_1_soh_calibration_status",
)
STORAGE_UNIT_1_BATTERY_PACK_2_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_1_battery_pack_2_soh_calibration_status",
)
STORAGE_UNIT_1_BATTERY_PACK_3_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_1_battery_pack_3_soh_calibration_status",
)
STORAGE_UNIT_2_BATTERY_PACK_1_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_2_battery_pack_1_soh_calibration_status",
)
STORAGE_UNIT_2_BATTERY_PACK_2_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_2_battery_pack_2_soh_calibration_status",
)
STORAGE_UNIT_2_BATTERY_PACK_3_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_2_battery_pack_3_soh_calibration_status",
)
STORAGE_UNIT_SOH_CALIBRATION_STATUS = RegisterName("storage_unit_soh_calibration_status")
STORAGE_UNIT_SOH_CALIBRATION_RELEASE_LOWER_LIMIT_OF_SOC = RegisterName(
    "storage_unit_soh_calibration_release_lower_limit_of_soc",
)
STORAGE_UNIT_1_BATTERY_PACK_1_SERIAL_NUMBER = RegisterName("storage_unit_1_battery_pack_1_serial_number")
STORAGE_UNIT_1_BATTERY_PACK_1_FIRMWARE_VERSION = RegisterName("storage_unit_1_battery_pack_1_firmware_version")
STORAGE_UNIT_1_BATTERY_PACK_1_WORKING_STATUS = RegisterName("storage_unit_1_battery_pack_1_working_status")
STORAGE_UNIT_1_BATTERY_PACK_1_STATE_OF_CAPACITY = RegisterName("storage_unit_1_battery_pack_1_state_of_capacity")
STORAGE_UNIT_1_BATTERY_PACK_1_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_1_battery_pack_1_charge_discharge_power",
)
STORAGE_UNIT_1_BATTERY_PACK_1_VOLTAGE = RegisterName("storage_unit_1_battery_pack_1_voltage")
STORAGE_UNIT_1_BATTERY_PACK_1_CURRENT = RegisterName("storage_unit_1_battery_pack_1_current")
STORAGE_UNIT_1_BATTERY_PACK_1_TOTAL_CHARGE = RegisterName("storage_unit_1_battery_pack_1_total_charge")
STORAGE_UNIT_1_BATTERY_PACK_1_TOTAL_DISCHARGE = RegisterName("storage_unit_1_battery_pack_1_total_discharge")
STORAGE_UNIT_1_BATTERY_PACK_2_SERIAL_NUMBER = RegisterName("storage_unit_1_battery_pack_2_serial_number")
STORAGE_UNIT_1_BATTERY_PACK_2_FIRMWARE_VERSION = RegisterName("storage_unit_1_battery_pack_2_firmware_version")
STORAGE_UNIT_1_BATTERY_PACK_2_WORKING_STATUS = RegisterName("storage_unit_1_battery_pack_2_working_status")
STORAGE_UNIT_1_BATTERY_PACK_2_STATE_OF_CAPACITY = RegisterName("storage_unit_1_battery_pack_2_state_of_capacity")
STORAGE_UNIT_1_BATTERY_PACK_2_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_1_battery_pack_2_charge_discharge_power",
)
STORAGE_UNIT_1_BATTERY_PACK_2_VOLTAGE = RegisterName("storage_unit_1_battery_pack_2_voltage")
STORAGE_UNIT_1_BATTERY_PACK_2_CURRENT = RegisterName("storage_unit_1_battery_pack_2_current")
STORAGE_UNIT_1_BATTERY_PACK_2_TOTAL_CHARGE = RegisterName("storage_unit_1_battery_pack_2_total_charge")
STORAGE_UNIT_1_BATTERY_PACK_2_TOTAL_DISCHARGE = RegisterName("storage_unit_1_battery_pack_2_total_discharge")
STORAGE_UNIT_1_BATTERY_PACK_3_SERIAL_NUMBER = RegisterName("storage_unit_1_battery_pack_3_serial_number")
STORAGE_UNIT_1_BATTERY_PACK_3_FIRMWARE_VERSION = RegisterName("storage_unit_1_battery_pack_3_firmware_version")
STORAGE_UNIT_1_BATTERY_PACK_3_WORKING_STATUS = RegisterName("storage_unit_1_battery_pack_3_working_status")
STORAGE_UNIT_1_BATTERY_PACK_3_STATE_OF_CAPACITY = RegisterName("storage_unit_1_battery_pack_3_state_of_capacity")
STORAGE_UNIT_1_BATTERY_PACK_3_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_1_battery_pack_3_charge_discharge_power",
)
STORAGE_UNIT_1_BATTERY_PACK_3_VOLTAGE = RegisterName("storage_unit_1_battery_pack_3_voltage")
STORAGE_UNIT_1_BATTERY_PACK_3_CURRENT = RegisterName("storage_unit_1_battery_pack_3_current")
STORAGE_UNIT_1_BATTERY_PACK_3_TOTAL_CHARGE = RegisterName("storage_unit_1_battery_pack_3_total_charge")
STORAGE_UNIT_1_BATTERY_PACK_3_TOTAL_DISCHARGE = RegisterName("storage_unit_1_battery_pack_3_total_discharge")
STORAGE_UNIT_2_BATTERY_PACK_1_SERIAL_NUMBER = RegisterName("storage_unit_2_battery_pack_1_serial_number")
STORAGE_UNIT_2_BATTERY_PACK_1_FIRMWARE_VERSION = RegisterName("storage_unit_2_battery_pack_1_firmware_version")
STORAGE_UNIT_2_BATTERY_PACK_1_WORKING_STATUS = RegisterName("storage_unit_2_battery_pack_1_working_status")
STORAGE_UNIT_2_BATTERY_PACK_1_STATE_OF_CAPACITY = RegisterName("storage_unit_2_battery_pack_1_state_of_capacity")
STORAGE_UNIT_2_BATTERY_PACK_1_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_2_battery_pack_1_charge_discharge_power",
)
STORAGE_UNIT_2_BATTERY_PACK_1_VOLTAGE = RegisterName("storage_unit_2_battery_pack_1_voltage")
STORAGE_UNIT_2_BATTERY_PACK_1_CURRENT = RegisterName("storage_unit_2_battery_pack_1_current")
STORAGE_UNIT_2_BATTERY_PACK_1_TOTAL_CHARGE = RegisterName("storage_unit_2_battery_pack_1_total_charge")
STORAGE_UNIT_2_BATTERY_PACK_1_TOTAL_DISCHARGE = RegisterName("storage_unit_2_battery_pack_1_total_discharge")
STORAGE_UNIT_2_BATTERY_PACK_2_SERIAL_NUMBER = RegisterName("storage_unit_2_battery_pack_2_serial_number")
STORAGE_UNIT_2_BATTERY_PACK_2_FIRMWARE_VERSION = RegisterName("storage_unit_2_battery_pack_2_firmware_version")
STORAGE_UNIT_2_BATTERY_PACK_2_WORKING_STATUS = RegisterName("storage_unit_2_battery_pack_2_working_status")
STORAGE_UNIT_2_BATTERY_PACK_2_STATE_OF_CAPACITY = RegisterName("storage_unit_2_battery_pack_2_state_of_capacity")
STORAGE_UNIT_2_BATTERY_PACK_2_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_2_battery_pack_2_charge_discharge_power",
)
STORAGE_UNIT_2_BATTERY_PACK_2_VOLTAGE = RegisterName("storage_unit_2_battery_pack_2_voltage")
STORAGE_UNIT_2_BATTERY_PACK_2_CURRENT = RegisterName("storage_unit_2_battery_pack_2_current")
STORAGE_UNIT_2_BATTERY_PACK_2_TOTAL_CHARGE = RegisterName("storage_unit_2_battery_pack_2_total_charge")
STORAGE_UNIT_2_BATTERY_PACK_2_TOTAL_DISCHARGE = RegisterName("storage_unit_2_battery_pack_2_total_discharge")
STORAGE_UNIT_2_BATTERY_PACK_3_SERIAL_NUMBER = RegisterName("storage_unit_2_battery_pack_3_serial_number")
STORAGE_UNIT_2_BATTERY_PACK_3_FIRMWARE_VERSION = RegisterName("storage_unit_2_battery_pack_3_firmware_version")
STORAGE_UNIT_2_BATTERY_PACK_3_WORKING_STATUS = RegisterName("storage_unit_2_battery_pack_3_working_status")
STORAGE_UNIT_2_BATTERY_PACK_3_STATE_OF_CAPACITY = RegisterName("storage_unit_2_battery_pack_3_state_of_capacity")
STORAGE_UNIT_2_BATTERY_PACK_3_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_2_battery_pack_3_charge_discharge_power",
)
STORAGE_UNIT_2_BATTERY_PACK_3_VOLTAGE = RegisterName("storage_unit_2_battery_pack_3_voltage")
STORAGE_UNIT_2_BATTERY_PACK_3_CURRENT = RegisterName("storage_unit_2_battery_pack_3_current")
STORAGE_UNIT_2_BATTERY_PACK_3_TOTAL_CHARGE = RegisterName("storage_unit_2_battery_pack_3_total_charge")
STORAGE_UNIT_2_BATTERY_PACK_3_TOTAL_DISCHARGE = RegisterName("storage_unit_2_battery_pack_3_total_discharge")
STORAGE_UNIT_1_BATTERY_PACK_1_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_1_maximum_temperature")
STORAGE_UNIT_1_BATTERY_PACK_1_MINIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_1_minimum_temperature")
STORAGE_UNIT_1_BATTERY_PACK_2_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_2_maximum_temperature")
STORAGE_UNIT_1_BATTERY_PACK_2_MINIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_2_minimum_temperature")
STORAGE_UNIT_1_BATTERY_PACK_3_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_3_maximum_temperature")
STORAGE_UNIT_1_BATTERY_PACK_3_MINIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_3_minimum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_1_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_1_maximum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_1_MINIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_1_minimum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_2_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_2_maximum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_2_MINIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_2_minimum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_3_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_3_maximum_temperature")
STORAGE_UNIT_2_BATTERY_PACK_3_MINIMUM_TEMPERATURE = RegisterName("storage_unit_2_battery_pack_3_minimum_temperature")
SYSTEM_TIME = RegisterName("system_time")
SYSTEM_TIME_RAW = RegisterName("system_time_raw")
Q_U_CHARACTERISTIC_CURVE_MODEL = RegisterName("q_u_characteristic_curve_model")
Q_U_SCHEDULING_TRIGGER_POWER_PERCENTAGE = RegisterName("q_u_scheduling_trigger_power_percentage")
POWER_FACTOR_2 = RegisterName("power_factor_2")
REACTIVE_POWER_COMPENSATION = RegisterName("reactive_power_compensation")
REACTIVE_POWER_ADJUSTMENT_TIME = RegisterName("reactive_power_adjustment_time")
ACTIVE_POWER_ADJUSTMENT_MODE = RegisterName("active_power_adjustment_mode")
ACTIVE_POWER_ADJUSTMENT_VALUE = RegisterName("active_power_adjustment_value")
ACTIVE_POWER_ADJUSTMENT_COMMAND = RegisterName("active_power_adjustment_command")
ACTIVE_POWER_PERCENTAGE_DERATING = RegisterName("active_power_percentage_derating")
ACTIVE_POWER_FIXED_VALUE_DERATING = RegisterName("active_power_fixed_value_derating")
MAXIMUM_ACTIVE_POWER = RegisterName("maximum_active_power")
"""Maximum active power in watts on V1/V2 SUN2000 inverters (read-only U32 at 42178).

On V3, 42178 is the frequency-response trigger frequency (U16, gain 100).
Maximum active power on V3 is at 42023 (U32, gain 1000).
"""
REACTIVE_POWER_COMPENSATION_AT_NIGHT = RegisterName("reactive_power_compensation_at_night")
FIXED_REACTIVE_POWER_AT_NIGHT = RegisterName("fixed_reactive_power_at_night")
CHARACTERISTIC_CURVE_REACTIVE_POWER_ADJUSTMENT_TIME = RegisterName(
    "characteristic_curve_reactive_power_adjustment_time",
)
PERCENT_APPARENT_POWER = RegisterName("percent_apparent_power")
Q_U_SCHEDULING_EXIT_POWER_PERCENTAGE = RegisterName("q_u_scheduling_exit_power_percentage")
STARTUP = RegisterName("startup")
SHUTDOWN = RegisterName("shutdown")
GRID_CODE = RegisterName("grid_code")
MPPT_MULTIMODAL_SCANNING = RegisterName("mppt_multimodal_scanning")
MPPT_SCANNING_INTERVAL = RegisterName("mppt_scanning_interval")
MPPT_PREDICTED_POWER = RegisterName("mppt_predicted_power")
TIME_ZONE = RegisterName("time_zone")

WLAN_WAKEUP = RegisterName("wlan_wakeup")
PHASE_A_ACTIVE_POWER_PERCENTAGE = RegisterName("phase_a_active_power_percentage")
PHASE_B_ACTIVE_POWER_PERCENTAGE = RegisterName("phase_b_active_power_percentage")
PHASE_C_ACTIVE_POWER_PERCENTAGE = RegisterName("phase_c_active_power_percentage")

STORAGE_UNIT_1_PRODUCT_MODEL = RegisterName("storage_unit_1_product_model")
STORAGE_WORKING_MODE_A = RegisterName("storage_working_mode_a")
STORAGE_TIME_OF_USE_PRICE = RegisterName("storage_time_of_use_price")
STORAGE_LG_RESU_TIME_OF_USE_PRICE_PERIODS = RegisterName("storage_lg_resu_time_of_use_price_periods")
STORAGE_LCOE = RegisterName("storage_lcoe")
STORAGE_MAXIMUM_CHARGING_POWER = RegisterName("storage_maximum_charging_power")
STORAGE_MAXIMUM_DISCHARGING_POWER = RegisterName("storage_maximum_discharging_power")
STORAGE_POWER_LIMIT_GRID_TIED_POINT = RegisterName("storage_power_limit_grid_tied_point")
STORAGE_CHARGING_CUTOFF_CAPACITY = RegisterName("storage_charging_cutoff_capacity")
STORAGE_DISCHARGING_CUTOFF_CAPACITY = RegisterName("storage_discharging_cutoff_capacity")
STORAGE_FORCED_CHARGING_AND_DISCHARGING_PERIOD = RegisterName("storage_forced_charging_and_discharging_period")
STORAGE_FORCED_CHARGING_AND_DISCHARGING_POWER = RegisterName("storage_forced_charging_and_discharging_power")
STORAGE_WORKING_MODE_SETTINGS = RegisterName("storage_working_mode_settings")
STORAGE_CHARGE_FROM_GRID_FUNCTION = RegisterName("storage_charge_from_grid_function")
STORAGE_ESS_LOW_POWER = RegisterName("storage_ess_low_power")
STORAGE_GRID_CHARGE_CUTOFF_STATE_OF_CHARGE = RegisterName("storage_grid_charge_cutoff_state_of_charge")
STORAGE_UNIT_2_PRODUCT_MODEL = RegisterName("storage_unit_2_product_model")
STORAGE_FORCIBLE_CHARGE_DISCHARGE_WRITE = RegisterName("forcible_charge_discharge_write")
STORAGE_FORCIBLE_CHARGE_DISCHARGE_SOC = RegisterName("storage_forcible_charge_discharge_soc")
STORAGE_BACKUP_POWER_STATE_OF_CHARGE = RegisterName("storage_backup_power_state_of_charge")
STORAGE_UNIT_1_NO = RegisterName("storage_unit_1_no")
STORAGE_UNIT_2_NO = RegisterName("storage_unit_2_no")
STORAGE_FIXED_CHARGING_AND_DISCHARGING_PERIODS = RegisterName("storage_fixed_charging_and_discharging_periods")
STORAGE_POWER_OF_CHARGE_FROM_GRID = RegisterName("storage_power_of_charge_from_grid")
STORAGE_MAXIMUM_POWER_OF_CHARGE_FROM_GRID = RegisterName("storage_maximum_power_of_charge_from_grid")
STORAGE_FORCIBLE_CHARGE_DISCHARGE_SETTING_MODE = RegisterName("storage_forcible_charge_discharge_setting_mode")
STORAGE_FORCIBLE_CHARGE_POWER = RegisterName("storage_forcible_charge_power")
STORAGE_FORCIBLE_DISCHARGE_POWER = RegisterName("storage_forcible_discharge_power")
STORAGE_HUAWEI_LUNA2000_TIME_OF_USE_CHARGING_AND_DISCHARGING_PERIODS = RegisterName(
    "storage_huawei_luna2000_time_of_use_charging_and_discharging_periods",
)
STORAGE_EXCESS_PV_ENERGY_USE_IN_TOU = RegisterName("storage_excess_pv_energy_use_in_tou")
ACTIVE_POWER_CONTROL_MODE = RegisterName("active_power_control_mode")
MAXIMUM_FEED_GRID_POWER_WATT = RegisterName("maximum_feed_grid_power_watt")
MAXIMUM_FEED_GRID_POWER_PERCENT = RegisterName("maximum_feed_grid_power_percent")
DONGLE_PLANT_MAXIMUM_CHARGE_FROM_GRID_POWER = RegisterName("dongle_plant_maximum_charge_from_grid_power")
STORAGE_MAXIMUM_GRID_POWER_DURING_DISCHARGE = RegisterName(
    "storage_maximum_grid_power_during_discharge",
)
STORAGE_ADJUSTMENT_DEADBAND = RegisterName("storage_adjustment_deadband")
BACKUP_SWITCH_TO_OFF_GRID = RegisterName("backup_switch_to_off_grid")
BACKUP_VOLTAGE_INDEPENDENT_OPERATION = RegisterName("backup_voltage_independent_operation")
STORAGE_UNIT_1_PACK_1_NO = RegisterName("storage_unit_1_pack_1_no")
STORAGE_UNIT_1_PACK_2_NO = RegisterName("storage_unit_1_pack_2_no")
STORAGE_UNIT_1_PACK_3_NO = RegisterName("storage_unit_1_pack_3_no")
STORAGE_UNIT_2_PACK_1_NO = RegisterName("storage_unit_2_pack_1_no")
STORAGE_UNIT_2_PACK_2_NO = RegisterName("storage_unit_2_pack_2_no")
STORAGE_UNIT_2_PACK_3_NO = RegisterName("storage_unit_2_pack_3_no")
STORAGE_RECHARGE_SIGNAL = RegisterName("storage_recharge_signal")
"""Trigger maintenance storage recharge (write 1 to start, 0 to stop).

In FusionSolar app: Maintenance > Battery maintenance (or Energy storage maintenance)
> Forced charge and discharge. Select Working mode = Recharge (or Maintenance charge).

To perform a recharge action:
1. Set STORAGE_RECHARGE_TARGET_SOC (register 47783) to the desired target SOC (40% - 60%).
2. Write 1 to STORAGE_RECHARGE_SIGNAL (register 47780) to start charging.
   The battery will charge up to the target SOC and stop automatically.
   Write 0 to abort early.
"""
STORAGE_RECHARGE_TARGET_SOC = RegisterName("storage_recharge_target_soc")
"""Target State of Charge (40% - 60%) for maintenance storage recharge.

In FusionSolar app: Maintenance > Battery maintenance (or Energy storage maintenance)
> Forced charge and discharge. Select Working mode = Recharge (or Maintenance charge).

To perform a recharge action:
1. Set this register (47783) to the desired target SOC (allowed range: 40% - 60%).
2. Write 1 to STORAGE_RECHARGE_SIGNAL (register 47780) to start charging.
"""

REMOTE_CHARGE_DISCHARGE_CONTROL_MODE = RegisterName("remote_charge_discharge_control_mode")
DEFAULT_MAXIMUM_FEED_IN_POWER = RegisterName("default_maximum_feed_in_power")
DEFAULT_ACTIVE_POWER_CHANGE_GRADIENT = RegisterName("default_active_power_change_gradient")

STORAGE_CAPACITY_CONTROL_MODE = RegisterName("storage_capacity_control_mode")
STORAGE_CAPACITY_CONTROL_SOC_PEAK_SHAVING = RegisterName("storage_capacity_control_soc_peak_shaving")
STORAGE_CAPACITY_CONTROL_PERIODS = RegisterName("storage_capacity_control_periods")

SUN2000_EMMA = RegisterName("emma")
EMMA_SOFTWARE_VERSION = RegisterName("emma_software_version")
EMMA_MODEL = RegisterName("emma_model")

INVERTER_TOTAL_ABSORBED_ENERGY = RegisterName("inverter_total_absorbed_energy")
ENERGY_CHARGED_TODAY = RegisterName("energy_charged_today")
TOTAL_CHARGED_ENERGY = RegisterName("total_charged_energy")
ENERGY_DISCHARGED_TODAY = RegisterName("energy_discharged_today")
TOTAL_DISCHARGED_ENERGY = RegisterName("total_discharged_energy")
ESS_CHARGEABLE_ENERGY = RegisterName("ess_chargeable_energy")
ESS_DISCHARGEABLE_ENERGY = RegisterName("ess_dischargeable_energy")
RATED_ESS_CAPACITY = RegisterName("rated_ess_capacity")
CONSUMPTION_TODAY = RegisterName("consumption_today")
TOTAL_ENERGY_CONSUMPTION = RegisterName("total_energy_consumption")
FEED_IN_TO_GRID_TODAY = RegisterName("feed_in_to_grid_today")
TOTAL_FEED_IN_TO_GRID = RegisterName("total_feed_in_to_grid")
SUPPLY_FROM_GRID_TODAY = RegisterName("supply_from_grid_today")
TOTAL_SUPPLY_FROM_GRID = RegisterName("total_supply_from_grid")
INVERTER_ENERGY_YIELD_TODAY = RegisterName("inverter_energy_yield_today")
INVERTER_TOTAL_ENERGY_YIELD = RegisterName("inverter_total_energy_yield")
PV_YIELD_TODAY = RegisterName("pv_yield_today")
TOTAL_PV_ENERGY_YIELD = RegisterName("total_pv_energy_yield")
PV_OUTPUT_POWER = RegisterName("pv_output_power")
LOAD_POWER = RegisterName("load_power")
FEED_IN_POWER = RegisterName("feed_in_power")
BATTERY_CHARGE_DISCHARGE_POWER = RegisterName("battery_charge_discharge_power")
INVERTER_RATED_POWER = RegisterName("inverter_rated_power")
INVERTER_ACTIVE_POWER = RegisterName("inverter_active_power")
STATE_OF_CAPACITY = RegisterName("state_of_capacity")
ESS_CHARGEABLE_CAPACITY = RegisterName("ess_chargeable_capacity")
ESS_DISCHARGEABLE_CAPACITY = RegisterName("ess_dischargeable_capacity")
BACKUP_POWER_STATE_OF_CHARGE = RegisterName("backup_power_state_of_charge")
YIELD_THIS_MONTH = RegisterName("yield_this_month")
MONTHLY_ENERGY_CONSUMPTION = RegisterName("monthly_energy_consumption")
MONTHLY_FEED_IN_TO_GRID = RegisterName("monthly_feed_in_to_grid")
YIELD_THIS_YEAR = RegisterName("yield_this_year")
ANNUAL_ENERGY_CONSUMPTION = RegisterName("annual_energy_consumption")
YEARLY_FEED_IN_TO_GRID = RegisterName("yearly_feed_in_to_grid")
MONTHLY_SUPPLY_FROM_GRID = RegisterName("monthly_supply_from_grid")
YEARLY_SUPPLY_FROM_GRID = RegisterName("yearly_supply_from_grid")
BACKUP_TIME_NOTIFICATION_THRESHOLD = RegisterName("backup_time_notification_threshold")
"""Estimated remaining off-grid backup time (min), despite the name.

The public interface definitions label 30406 like the neighbouring setting. The FusionSolar app shows 30406 as the
remaining backup time (it reads 1107 and 513 min on an EMMA-A02, outside the threshold's 5-60 range); the warning
threshold is EMMA_BACKUP_TIME_WARNING_THRESHOLD (41216).
"""
ENERGY_CHARGED_THIS_MONTH = RegisterName("energy_charged_this_month")
ENERGY_DISCHARGED_THIS_MONTH = RegisterName("energy_discharged_this_month")
EMMA_EXTERNAL_METER_RUNNING_STATUS = RegisterName("emma_external_meter_running_status")
EMMA_EXTERNAL_METER_PHASE_A_VOLTAGE = RegisterName("emma_external_meter_phase_a_voltage")
EMMA_EXTERNAL_METER_PHASE_B_VOLTAGE = RegisterName("emma_external_meter_phase_b_voltage")
EMMA_EXTERNAL_METER_PHASE_C_VOLTAGE = RegisterName("emma_external_meter_phase_c_voltage")
EMMA_EXTERNAL_METER_LINE_VOLTAGE_A_B = RegisterName("emma_external_meter_line_voltage_a_b")
EMMA_EXTERNAL_METER_LINE_VOLTAGE_B_C = RegisterName("emma_external_meter_line_voltage_b_c")
EMMA_EXTERNAL_METER_LINE_VOLTAGE_C_A = RegisterName("emma_external_meter_line_voltage_c_a")
EMMA_EXTERNAL_METER_PHASE_A_CURRENT = RegisterName("emma_external_meter_phase_a_current")
EMMA_EXTERNAL_METER_PHASE_B_CURRENT = RegisterName("emma_external_meter_phase_b_current")
EMMA_EXTERNAL_METER_PHASE_C_CURRENT = RegisterName("emma_external_meter_phase_c_current")
EMMA_EXTERNAL_METER_ACTIVE_POWER = RegisterName("emma_external_meter_active_power")
EMMA_EXTERNAL_METER_POWER_FACTOR = RegisterName("emma_external_meter_power_factor")
EMMA_EXTERNAL_METER_APPARENT_POWER = RegisterName("emma_external_meter_apparent_power")
EMMA_EXTERNAL_METER_PHASE_A_ACTIVE_POWER = RegisterName("emma_external_meter_phase_a_active_power")
EMMA_EXTERNAL_METER_PHASE_B_ACTIVE_POWER = RegisterName("emma_external_meter_phase_b_active_power")
EMMA_EXTERNAL_METER_PHASE_C_ACTIVE_POWER = RegisterName("emma_external_meter_phase_c_active_power")
EMMA_EXTERNAL_METER_TOTAL_ACTIVE_ENERGY = RegisterName("emma_external_meter_total_active_energy")
EMMA_EXTERNAL_METER_TOTAL_NEGATIVE_ACTIVE_ENERGY = RegisterName("emma_external_meter_total_negative_active_energy")
EMMA_EXTERNAL_METER_TOTAL_POSITIVE_ACTIVE_ENERGY = RegisterName("emma_external_meter_total_positive_active_energy")
NUMBER_OF_INVERTERS_FOUND = RegisterName("number_of_inverters_found")
NUMBER_OF_CHARGERS_FOUND = RegisterName("number_of_chargers_found")
PHASE_A_VOLTAGE_BUILT_IN_ENERGY = RegisterName("phase_a_voltage_built_in_energy")
PHASE_B_VOLTAGE_BUILT_IN_ENERGY = RegisterName("phase_b_voltage_built_in_energy")
PHASE_C_VOLTAGE_BUILT_IN_ENERGY = RegisterName("phase_c_voltage_built_in_energy")
LINE_VOLTAGE_A_B_BUILT_IN_ENERGY = RegisterName("line_voltage_a_b_built_in_energy")
LINE_VOLTAGE_B_C_BUILT_IN_ENERGY = RegisterName("line_voltage_b_c_built_in_energy")
LINE_VOLTAGE_C_A_BUILT_IN_ENERGY = RegisterName("line_voltage_c_a_built_in_energy")
PHASE_A_CURRENT_BUILT_IN_ENERGY = RegisterName("phase_a_current_built_in_energy")
PHASE_B_CURRENT_BUILT_IN_ENERGY = RegisterName("phase_b_current_built_in_energy")
PHASE_C_CURRENT_BUILT_IN_ENERGY = RegisterName("phase_c_current_built_in_energy")
ACTIVE_POWER_BUILT_IN_ENERGY = RegisterName("active_power_built_in_energy")
POWER_FACTOR_BUILT_IN_ENERGY = RegisterName("power_factor_built_in_energy")
APPARENT_POWER_BUILT_IN_ENERGY = RegisterName("apparent_power_built_in_energy")
PHASE_A_ACTIVE_POWER_BUILT_IN_ENERGY = RegisterName("phase_a_active_power_built_in_energy")
PHASE_B_ACTIVE_POWER_BUILT_IN_ENERGY = RegisterName("phase_b_active_power_built_in_energy")
PHASE_C_ACTIVE_POWER_BUILT_IN_ENERGY = RegisterName("phase_c_active_power_built_in_energy")
TOTAL_ACTIVE_ENERGY_BUILT_IN_ENERGY = RegisterName("total_active_energy_built_in_energy")
TOTAL_NEGATIVE_ACTIVE_ENERGY_BUILT_IN_ENERGY = RegisterName(
    "total_negative_active_energy_built_in_energy",
)
TOTAL_POSITIVE_ACTIVE_ENERGY_BUILT_IN_ENERGY = RegisterName(
    "total_positive_active_energy_built_in_energy",
)
PHASE_A_VOLTAGE_EXTERNAL_ENERGY = RegisterName("phase_a_voltage_external_energy")
PHASE_B_VOLTAGE_EXTERNAL_ENERGY = RegisterName("phase_b_voltage_external_energy")
PHASE_C_VOLTAGE_EXTERNAL_ENERGY = RegisterName("phase_c_voltage_external_energy")
LINE_VOLTAGE_A_B_EXTERNAL_ENERGY = RegisterName("line_voltage_a_b_external_energy")
LINE_VOLTAGE_B_C_EXTERNAL_ENERGY = RegisterName("line_voltage_b_c_external_energy")
LINE_VOLTAGE_C_A_EXTERNAL_ENERGY = RegisterName("line_voltage_c_a_external_energy")
PHASE_A_CURRENT_EXTERNAL_ENERGY = RegisterName("phase_a_current_external_energy")
PHASE_B_CURRENT_EXTERNAL_ENERGY = RegisterName("phase_b_current_external_energy")
PHASE_C_CURRENT_EXTERNAL_ENERGY = RegisterName("phase_c_current_external_energy")
ACTIVE_POWER_EXTERNAL_ENERGY = RegisterName("active_power_external_energy")
POWER_FACTOR_EXTERNAL_ENERGY = RegisterName("power_factor_external_energy")
APPARENT_POWER_EXTERNAL_ENERGY = RegisterName("apparent_power_external_energy")
PHASE_A_ACTIVE_POWER_EXTERNAL_ENERGY = RegisterName("phase_a_active_power_external_energy")
PHASE_B_ACTIVE_POWER_EXTERNAL_ENERGY = RegisterName("phase_b_active_power_external_energy")
PHASE_C_ACTIVE_POWER_EXTERNAL_ENERGY = RegisterName("phase_c_active_power_external_energy")
TOTAL_ACTIVE_ENERGY_EXTERNAL_ENERGY = RegisterName("total_active_energy_external_energy")
TOTAL_NEGATIVE_ACTIVE_ENERGY_EXTERNAL_ENERGY = RegisterName(
    "total_negative_active_energy_external_energy",
)
TOTAL_POSITIVE_ACTIVE_ENERGY_EXTERNAL_ENERGY = RegisterName(
    "total_positive_active_energy_external_energy",
)
EMMA_ESS_CONTROL_MODE = RegisterName("emma_ess_control_mode")
EMMA_TOU_PREFERRED_USE_OF_SURPLUS_PV_POWER = RegisterName("emma_tou_preferred_use_of_surplus_pv_power")
EMMA_TOU_MAXIMUM_POWER_FOR_CHARGING_BATTERIES_FROM_GRID = RegisterName(
    "emma_tou_maximum_power_for_charging_batteries_from_grid",
)
EMMA_TOU_PERIODS = RegisterName("emma_tou_periods")
EMMA_POWER_CONTROL_MODE_AT_GRID_CONNECTION_POINT = RegisterName("emma_power_control_mode_at_grid_connection_point")
EMMA_LIMITATION_MODE = RegisterName("emma_limitation_mode")
EMMA_MAXIMUM_FEED_GRID_POWER_WATT = RegisterName("emma_maximum_feed_grid_power_watt")
EMMA_MAXIMUM_FEED_GRID_POWER_PERCENT = RegisterName("emma_maximum_feed_grid_power_percent")
EMMA_3PHASE_IMBALANCE_CONTROL = RegisterName("emma_3phase_imbalance_control")
EMMA_POWER_SUPPLY_CONFIGURATION = RegisterName("emma_power_supply_configuration")
EMMA_CONSIDER_MAINS_FAULTY_IF = RegisterName("emma_consider_mains_faulty_if")
EMMA_DST_STATE = RegisterName("emma_dst_state")
EMMA_LOCAL_TIME = RegisterName("emma_local_time")
EMMA_SYSTEM_TIME = RegisterName("emma_system_time")
LOCAL_TIME_YEAR = RegisterName("local_time_year")
EMMA_FEATURE_MASK_30122 = RegisterName("emma_feature_mask_30122")
"""Feature mask flags for EMMA (register 30122)."""
EMMA_FEATURE_MASK_30124 = RegisterName("emma_feature_mask_30124")
"""Feature mask flags for EMMA (register 30124)."""
EMMA_FEATURE_MASK_30126 = RegisterName("emma_feature_mask_30126")
"""Feature mask flags for EMMA (register 30126)."""
EMMA_FEATURE_MASK_30164 = RegisterName("emma_feature_mask_30164")
"""Inverted (disable/hide) feature bitmask for EMMA (register 30164)."""
EMMA_FEATURE_MASK_30172 = RegisterName("emma_feature_mask_30172")
"""Feature mask flags for EMMA (register 30172)."""
EMMA_CAPACITY_CONTROL_MIN_SOC_PEAK_SHAVING = RegisterName("emma_capacity_control_min_soc_peak_shaving")
"""Minimum allowed peak shaving SOC bound reported by EMMA (register 30700)."""
EMMA_CAPACITY_CONTROL_MAX_SOC_PEAK_SHAVING = RegisterName("emma_capacity_control_max_soc_peak_shaving")
"""Maximum allowed peak shaving SOC bound reported by EMMA (register 30701)."""
EMMA_BATTERY_PRODUCT_MODEL = RegisterName("emma_battery_product_model")
"""Site-level energy storage product model managed by EMMA (register 30706)."""
EMMA_CAPACITY_CONTROL_MODE = RegisterName("emma_capacity_control_mode")
"""EMMA peak shaving / capacity control limitation mode (register 40200)."""
EMMA_CAPACITY_CONTROL_SOC_PEAK_SHAVING = RegisterName("emma_capacity_control_soc_peak_shaving")
"""EMMA peak shaving backup SOC (register 40201)."""
EMMA_CAPACITY_CONTROL_PERIODS = RegisterName("emma_capacity_control_periods")
"""EMMA peak shaving / capacity control periods (register 40202)."""

CHARGER_SOFTWARE_VERSION = RegisterName("charger_software_version")
"""Software version string of the charger."""
CHARGER_ESN = RegisterName("charger_serial_number")
"""Electronic Serial Number (ESN) of the charger."""
CHARGER_BSP_VERSION = RegisterName("charger_bsp_version")
"""Board Support Package (BSP) firmware version of the charger."""
CHARGER_SOFTWARE_ID = RegisterName("charger_software_id")
"""Software unique component identifier / build ID of the charger component (unsigned 16-bit integer)."""
CHARGER_HARDWARE_VERSION = RegisterName("charger_hardware_version")
"""Hardware version string of the charger."""
CHARGER_ELECTRONIC_LABEL = RegisterName("charger_electronic_label")
"""Electronic label of the charger."""
CHARGER_RATED_POWER = RegisterName("charger_rated_power")
"""Rated maximum power output of the charger (kW)."""
CHARGER_MODEL = RegisterName("charger_model")
"""Charger model name string."""
CHARGER_CONNECTOR_COUNT = RegisterName("charger_connector_count")
"""Number of physical charging connectors / interfaces on the charger (typically 1 for home AC chargers)."""
CHARGER_BLUETOOTH_NAME = RegisterName("charger_bluetooth_name")
"""Bluetooth broadcasting name of the charger."""
CHARGER_AC_TYPE = RegisterName("charger_ac_type")
"""Regional AC charger classification type (see ChargerAcType: 0: China / CBG, 1: Europe)."""
CHARGER_NETWORKING_RESULT = RegisterName("charger_networking_result")
"""Charger networking configuration outcome (see ChargerNetworkingResult: 0: Success, 1: Failure)."""
CHARGER_DISPATCH_SCENARIO = RegisterName("charger_dispatch_scenario")
"""Energy scheduling / dispatch scenario (see ChargerDispatchScenario).

0: PV+ESS+Charger without meter, 1: with meter, 2: PV+ESS 2.0.
Note: Not supported or does not respond on all charger models/firmwares (e.g. SCharger-22KT-S0).
"""

# SCharger Body Telemetry (0xb209)
CHARGER_PHASE_A_VOLTAGE = RegisterName("charger_phase_a_voltage")
"""Phase A AC supply voltage measured at charger (V)."""
CHARGER_PHASE_B_VOLTAGE = RegisterName("charger_phase_b_voltage")
"""Phase B AC supply voltage measured at charger (V)."""
CHARGER_PHASE_C_VOLTAGE = RegisterName("charger_phase_c_voltage")
"""Phase C AC supply voltage measured at charger (V)."""
CHARGER_TOTAL_ENERGY_CHARGED = RegisterName("charger_total_energy_charged")
"""Cumulative electrical energy delivered by the charger across all sessions (kWh)."""
CHARGER_TEMPERATURE = RegisterName("charger_temperature")
"""Internal enclosure / internal board temperature of the charger (°C)."""
CHARGER_MIN_CHARGING_POWER = RegisterName("charger_min_charging_power")
"""Minimum allowable charging power setpoint lower bound (default: 1.4 kW)."""
CHARGER_MAX_CHARGING_POWER = RegisterName("charger_max_charging_power")
"""Maximum allowable charging power setpoint upper bound (7.4 kW for 1-phase or 22.0 kW for 3-phase)."""
CHARGER_WIFI_SIGNAL_STRENGTH = RegisterName("charger_wifi_signal_strength")
"""Wi-Fi signal strength RSSI (dBm)."""
CHARGER_CHARGING_WAIT_REASON = RegisterName("charger_charging_wait_reason")
"""Operational waiting cause when charging is paused or pending.

0: Unknown, 1: Waiting for EV, 2: Home power excessive, 3: Insufficient green power, 4: Phase switching.
"""
CHARGER_METER_CONNECT_STATUS = RegisterName("charger_meter_connect_status")
"""External power meter connection status (see ChargerMeterConnectStatus: 0: Disconnected, 1: Connected).

Maps to `meterConnect` in the FusionSolar app, which controls display of the power meter icon
on the charger overview screen.
"""

# SCharger Gun / Connector Telemetry (0xb20a)
CHARGER_GUN_NUMBER = RegisterName("charger_gun_number")
"""Charging connector / gun index number (typically 1)."""
CHARGER_GUN_TYPE = RegisterName("charger_gun_type")
"""Charging connector interface type (see ChargerGunType: 0: GB18487 / Type 2)."""
CHARGER_GUN_RATED_POWER = RegisterName("charger_gun_rated_power")
"""Rated maximum output power of this charging connector (kW).

On three-phase chargers, this may report the per-phase rating (e.g. 7.4 kW on a 22 kW charger).
"""
CHARGER_GUN_WORK_STATUS = RegisterName("charger_gun_work_status")
"""Operating status of the charging gun (see ChargerGunWorkStatus)."""
CHARGER_OUTPUT_RELAY_STATUS = RegisterName("charger_output_relay_status")
"""Output main contactor / relay state (see ChargerOutputRelayStatus: 0: Disconnected / Open, 1: Connected / Closed)."""
CHARGER_GUN_TEMPERATURE = RegisterName("charger_gun_temperature")
"""Temperature at the charging gun connector plug head (°C)."""
CHARGER_GUN_PHASE_A_VOLTAGE = RegisterName("charger_gun_phase_a_voltage")
"""Phase A AC output voltage delivered to EV (V)."""
CHARGER_GUN_PHASE_B_VOLTAGE = RegisterName("charger_gun_phase_b_voltage")
"""Phase B AC output voltage delivered to EV (V)."""
CHARGER_GUN_PHASE_C_VOLTAGE = RegisterName("charger_gun_phase_c_voltage")
"""Phase C AC output voltage delivered to EV (V)."""
CHARGER_GUN_PHASE_A_CURRENT = RegisterName("charger_gun_phase_a_current")
"""Phase A AC output current delivered to EV (A)."""
CHARGER_GUN_PHASE_B_CURRENT = RegisterName("charger_gun_phase_b_current")
"""Phase B AC output current delivered to EV (A)."""
CHARGER_GUN_PHASE_C_CURRENT = RegisterName("charger_gun_phase_c_current")
"""Phase C AC output current delivered to EV (A)."""
CHARGER_GUN_OUTPUT_POWER = RegisterName("charger_gun_output_power")
"""Real-time total output charging active power (kW)."""
CHARGER_GUN_TOTAL_ENERGY_CHARGED = RegisterName("charger_gun_total_energy_charged")
"""Cumulative charging energy delivered through this connector (kWh)."""
CHARGER_PWM_DUTY_CYCLE = RegisterName("charger_pwm_duty_cycle")
"""Control Pilot (CP) communication PWM duty cycle percentage signal (%)."""
CHARGER_GUN_LOCK_STATUS = RegisterName("charger_gun_lock_status")
"""Mechanical connector lock status (see ChargerGunLockStatus: 0: Locked, 1: Unlocked)."""
CHARGER_CABLE_MAX_CURRENT = RegisterName("charger_cable_max_current")
"""Maximum current capacity rating of the plugged cable detected via PP resistor (A)."""
CHARGER_REPORTED_WORK_MODE = RegisterName("charger_reported_work_mode")
"""Reported operational mode (see ChargerReportedWorkMode: 0: Fast Charging, 1: Green Power, 2: Next Trip Mode)."""
CHARGER_PLANNED_DEPARTURE_TIME = RegisterName("charger_planned_departure_time")
"""Scheduled departure / travel time (Unix timestamp)."""
CHARGER_TARGET_CHARGED_ENERGY = RegisterName("charger_target_charged_energy")
"""Target energy to deliver before planned departure (kWh)."""
CHARGER_CHARGING_METHOD = RegisterName("charger_charging_method")
"""Active charging session control method (see ChargerChargingMethod: 0: Immediate, 1: Scheduled, 2: Next Trip)."""

# SCharger Configuration & Holding Registers (0xb209)
CHARGER_DYNAMIC_POWER_THRESHOLD = RegisterName("charger_dynamic_power_threshold")
"""Dynamic power limit threshold setpoint (kW), bounded between min power and max fixed power."""
CHARGER_ORDERLY_CHARGING_POWER = RegisterName("charger_orderly_charging_power")
"""Power setpoint during scheduled / orderly charging sessions (1.0 ~ 100.0 kW)."""
CHARGER_MAIN_BREAKER_CAPACITY = RegisterName("charger_main_breaker_capacity")
"""Household incoming main service circuit breaker / air switch rating (0 ~ 250 A) for overload prevention."""
CHARGER_GROUNDING_SYSTEM = RegisterName("charger_grounding_system")
"""Grounding / earthing system type (see ChargerGroundingSystem: 0: TN/TT system, 1: IT system)."""
CHARGER_NETWORKING_MODE = RegisterName("charger_networking_mode")
"""Network connection interface (see ChargerNetworkingMode: 0: Fast Ethernet FE, 1: Wi-Fi)."""
CHARGER_DHCP_ENABLED = RegisterName("charger_dhcp_enabled")
"""DHCP client state (see ChargerDhcpStatus: 0: Enabled / On, 1: Disabled / Off)."""
CHARGER_IP_ADDRESS = RegisterName("charger_ip_address")
"""Static IPv4 address of the charger (spans registers 40012-40013, 32-bit big-endian integer)."""
CHARGER_SUBNET_MASK = RegisterName("charger_subnet_mask")
"""IPv4 subnet mask of the charger (spans registers 40014-40015, 32-bit big-endian integer)."""
CHARGER_GATEWAY_ADDRESS = RegisterName("charger_gateway_address")
"""IPv4 default gateway address of the charger (spans registers 40016-40017, 32-bit big-endian integer)."""
CHARGER_PRIMARY_DNS = RegisterName("charger_primary_dns")
"""Primary DNS server IPv4 address (spans registers 40018-40019, 32-bit big-endian integer)."""
CHARGER_SECONDARY_DNS = RegisterName("charger_secondary_dns")
"""Secondary DNS server IPv4 address (spans registers 40020-40021, 32-bit big-endian integer)."""
CHARGER_CONFIGURED_DEVICE_NAME = RegisterName("charger_configured_device_name")
"""User-configured custom device name string (up to 20 ASCII characters)."""
CHARGER_CONTACTOR_CONTROL_MODE = RegisterName("charger_contactor_control_mode")
"""Contactor control mode (see ChargerContactorControlMode: 0: Single-phase, 1: Three-phase)."""
CHARGER_FACTORY_RESET = RegisterName("charger_factory_reset")
"""Command to restore charger parameters to factory defaults (see ChargerFactoryReset: write 0)."""
CHARGER_AC_WIRING_MODE = RegisterName("charger_ac_wiring_mode")
"""AC grid supply wiring format (see ChargerAcWiringMode: 0: Single-phase, 1: Three-phase four-wire)."""
CHARGER_INDICATOR_LIGHT_STATUS = RegisterName("charger_indicator_light_status")
"""Status / mode of the charger ring indicator LED light language (灯语状态, see ChargerIndicatorLightStatus).

Read-only 32-bit register spanning Modbus addresses 40038 and 40039. The FusionSolar app only reads it for display.
"""
CHARGER_SYSTEM_CATEGORY = RegisterName("charger_system_category")
"""System major equipment category classification code (spans registers 40040-40041)."""
CHARGER_MAX_FIXED_POWER = RegisterName("charger_max_fixed_power")
"""Maximum fixed charging power ceiling (spans registers 40054-40055, bounded between min 30510 and max 30512)."""
CHARGER_ALLOW_VERSION_ROLLBACK = RegisterName("charger_allow_version_rollback")
"""Permission flag allowing firmware rollback (see ChargerVersionRollback: 0: Disallow, 1: Allow)."""
CHARGER_FEATURE_MASK_4 = RegisterName("charger_feature_mask_4")
"""Feature capability bitmask 4 (unsigned 32-bit integer bitmask)."""
CHARGER_RANDOM_DELAY_CHARGING = RegisterName("charger_random_delay_charging")
"""Random delay charging mode to prevent grid surges (0: Disabled, 1: Enabled)."""
CHARGER_MAX_DELAY_TIME = RegisterName("charger_max_delay_time")
"""Maximum randomized charging delay duration in seconds (0 ~ 300 s)."""
CHARGER_INPUT_UNDERVOLTAGE_ALARM_THRESHOLD = RegisterName("charger_input_undervoltage_alarm_threshold")
"""AC input undervoltage alarm trigger voltage threshold (60.0 ~ 300.0 V)."""
CHARGER_INPUT_UNDERVOLTAGE_ALARM_FILTER_TIME = RegisterName("charger_input_undervoltage_alarm_filter_time")
"""AC input undervoltage alarm filter / confirmation persistence duration (3 ~ 30 s)."""

# SCharger Gun Settings (0xb20a & 0xb209)
CHARGER_GUN_WORK_MODE = RegisterName("charger_gun_work_mode")
"""Operating mode setting for the charging gun (see ChargerGunWorkMode: 0: Fast Charging, 1: Green Power Priority)."""
CHARGER_GUN_MAX_CURRENT = RegisterName("charger_gun_max_current")
"""Maximum charging current limit setpoint (0.0 ~ 32.0 A)."""
CHARGER_SINGLE_THREE_PHASE_SWITCH = RegisterName("charger_single_three_phase_switch")
"""Automatic single-phase to three-phase switching permission (0: Disabled, 1: Enabled)."""
CHARGER_GUN_LOCK_CONTROL_MODE = RegisterName("charger_gun_lock_control_mode")
"""Connector locking behavior policy (see ChargerGunLockControlMode: 0: Manual, 1: Charging only, 2: When plugged)."""
CHARGER_MAX_POWER_FROM_GRID = RegisterName("charger_max_power_from_grid")
"""Maximum power permitted to be imported from the electrical grid during EV charging (0.0 ~ 22.0 kW)."""
CHARGER_SURPLUS_POWER_START_THRESHOLD = RegisterName("charger_surplus_power_start_threshold")
"""Surplus solar export power threshold required before initiating charging in Green Power mode (1.4 ~ 22.0 kW)."""
CHARGER_GUN_LOCK_PRESENT = RegisterName("charger_gun_lock_present")
"""Presence of motorized connector lock hardware (see ChargerGunLockPresence: 0: Present, 1: Not present)."""
CHARGER_METER_DERATING_CHARGE_CURRENT = RegisterName("charger_meter_derating_charge_current")
"""Fallback derated charging current applied if external power meter communication is lost (6 ~ 32 A)."""
CHARGER_MIN_START_POWER = RegisterName("charger_min_start_power")
"""Lower bound for the charger's surplus power start threshold (CHARGER_SURPLUS_POWER_START_THRESHOLD, 41010).

Firmware-dependent: 0.5 kW on an SCharger-22KT-S0.
"""
CHARGER_ELECTRICITY_PRIORITY = RegisterName("charger_electricity_priority")
"""Household energy consumption priority level (integer ranking 1 to 100, where 1 is highest priority).

Read on an SCharger-22KT-S0 behind an EMMA: the connector unit answers 41018 (100), the charger unit rejects it.
"""
CHARGER_DYNAMIC_POWER_CONTROL = RegisterName("charger_dynamic_power_control")
"""Dynamic power control / overload avoidance switch (0: Disabled, 1: Enabled)."""
CHARGER_ONLINE_STATUS = RegisterName("charger_online_status")
"""Charger communication status.

Raw value may include hardware flags (e.g. 0xB001 with low byte indicating online status).
"""

DAYLIGHT_SAVING_TIME = RegisterName("daylight_saving_time")
SDONGLE_TYPE = RegisterName("sdongle_type")
SDONGLE_DEVICE_SEARCH_STATUS = RegisterName("sdongle_device_search_status")
SDONGLE_DEVICE_CHANGE_SEQUENCE_NUMBER = RegisterName("sdongle_change_sequence_number")
SDONGLE_MAXIMUM_DEVICES_ALLOWED = RegisterName("sdongle_maximum_devices_allowed")
SDONGLE_WIRELESS_ROUTE_ACCESS_SIGNAL_STRENGTH = RegisterName("sdongle_wireless_route_access_signal_strength")
SDONGLE_MONTHLY_USED_TRAFFIC_4G = RegisterName("sdongle_monthly_used_traffic_4g")
SDONGLE_MONTHLY_REMAINING_TRAFFIC_4G = RegisterName("sdongle_monthly_remaining_traffic_4g")
SDONGLE_AVERAGE_DAILY_USED_TRAFFIC_4G = RegisterName("sdongle_average_daily_used_traffic_4g")
SDONGLE_TRAFFIC_STATUS_4G = RegisterName("sdongle_traffic_status_4g")
SDONGLE_IMEI_4G = RegisterName("sdongle_imei_4g")
SDONGLE_SIGNAL_STRENGTH_4G = RegisterName("sdongle_signal_strength_4g")
SDONGLE_SYSTEM_4G = RegisterName("sdongle_system_4g")
SDONGLE_CARRIER_4G = RegisterName("sdongle_carrier_4g")
SDONGLE_RESET = RegisterName("sdongle_reset")
SDONGLE_APPLICATION_LAYER_HEARTBEAT_PERIOD = RegisterName("sdongle_application_layer_heartbeat_period")
SDONGLE_TCP_HEARTBEAT_PERIOD = RegisterName("sdongle_tcp_heartbeat_period")
SDONGLE_NMS_SERVER = RegisterName("sdongle_nms_server")
SDONGLE_NMS_SERVER_PORT1 = RegisterName("sdongle_nms_server_port1")
SDONGLE_SSL_ENCRYPTION = RegisterName("sdongle_ssl_encryption")
SDONGLE_NMS_SERVER_PORT2 = RegisterName("sdongle_nms_server_port2")
SDONGLE_PORT_MODE = RegisterName("sdongle_port_mode")
SDONGLE_REGISTRATION_STATUS = RegisterName("sdongle_registration_status")
SDONGLE_UNSOLICITED_REPORT_INTERVAL = RegisterName("sdongle_unsolicited_report_interval")
SDONGLE_REPORTED_DATA_RECORD_PERIOD = RegisterName("sdongle_reported_data_record_period")
SDONGLE_NTP_TIME_SYNCHRONIZATION = RegisterName("sdongle_ntp_time_synchronization")
SDONGLE_CARD_NUMBER_4G = RegisterName("sdongle_card_number_4g")
SDONGLE_NETWORK_MODE_4G = RegisterName("sdongle_network_mode_4g")
SDONGLE_TRAFFIC_PACKAGE_4G = RegisterName("sdongle_traffic_package_4g")
SDONGLE_MONTHLY_USED_TRAFFIC_CORRECTION_4G = RegisterName("sdongle_monthly_used_traffic_correction_4g")
SDONGLE_CONNECTION_PORT = RegisterName("sdongle_connection_port")
SDONGLE_DEVICE_OPERATION_SN = RegisterName("sdongle_device_operation")
SDONGLE_DEVICE_OPERATION_COMMAND = RegisterName("sdongle_device_operation_command")
SDONGLE_START_DEVICE_SEARCH = RegisterName("sdongle_start_device_search")
SDONGLE_TOTAL_INPUT_POWER = RegisterName("sdongle_total_input_power")
SDONGLE_LOAD_POWER = RegisterName("sdongle_load_power")
SDONGLE_GRID_POWER = RegisterName("sdongle_grid_power")
SDONGLE_TOTAL_BATTERY_POWER = RegisterName("sdongle_total_battery_power")
SDONGLE_TOTAL_ACTIVE_POWER = RegisterName("sdongle_total_active_power")

SMARTLOGGER_DATE_TIME = RegisterName("smartlogger_date_time")
SMARTLOGGER_CITY = RegisterName("smartlogger_city")
SMARTLOGGER_DAYLIGHT_SAVING_TIME_DST = RegisterName("smartlogger_daylight_saving_time_dst")
SMARTLOGGER_TIME_ZONE = RegisterName("smartlogger_time_zone")
SMARTLOGGER_DST_STATE = RegisterName("smartlogger_dst_state")
SMARTLOGGER_DST_OFFSET = RegisterName("smartlogger_dst_offset")
SMARTLOGGER_LOCAL_TIME = RegisterName("smartlogger_local_time")
SMARTLOGGER_PV_INVERTER_SHUTDOWN = RegisterName("smartlogger_pv_inverter_shutdown")
SMARTLOGGER_PV_INVERTER_STARTUP = RegisterName("smartlogger_pv_inverter_startup")
SMARTLOGGER_ESS_SHUTDOWN = RegisterName("smartlogger_ess_shutdown")
SMARTLOGGER_ESS_STARTUP = RegisterName("smartlogger_ess_startup")
SMARTLOGGER_STARTUP = RegisterName("smartlogger_startup")
SMARTLOGGER_SHUTDOWN = RegisterName("smartlogger_shutdown")
SMARTLOGGER_STARTUP_SHUTDOWN = RegisterName("smartlogger_startup_shutdown")
SMARTLOGGER_STARTUP_SHUTDOWN_ESS = RegisterName("smartlogger_startup_shutdown_ess")
SMARTLOGGER_TRANSFER_TRIP = RegisterName("smartlogger_transfer_trip")
SMARTLOGGER_ARRAY_RESET = RegisterName("smartlogger_array_reset")
SMARTLOGGER_QUANTITY_OF_RUNNING_PV_INVERTERS = RegisterName("smartlogger_quantity_of_running_pv_inverters")
SMARTLOGGER_QUANTITY_OF_RUNNING_ESS_PCSS = RegisterName("smartlogger_quantity_of_running_ess_pcss")
SMARTLOGGER_ESS_END_OF_DISCHARGE_SOC = RegisterName("smartlogger_ess_end_of_discharge_soc")
SMARTLOGGER_ESS_END_OF_CHARGE_SOC = RegisterName("smartlogger_ess_end_of_charge_soc")
SMARTLOGGER_ACTIVE_PV_POWER_ADJUSTMENT_IN_FIXED_VALUE = RegisterName(
    "smartlogger_active_pv_power_adjustment_in_fixed_value",
)
SMARTLOGGER_ACTIVE_PV_POWER_ADJUSTMENT_IN_PERCENTAGE = RegisterName(
    "smartlogger_active_pv_power_adjustment_in_percentage",
)
SMARTLOGGER_ACTIVE_ESS_POWER_ADJUSTMENT_IN_FIXED_VALUE = RegisterName(
    "smartlogger_active_ess_power_adjustment_in_fixed_value",
)
SMARTLOGGER_ACTIVE_ESS_POWER_ADJUSTMENT_IN_PERCENTAGE = RegisterName(
    "smartlogger_active_ess_power_adjustment_in_percentage",
)
SMARTLOGGER_REACTIVE_PV_POWER_ADJUSTMENT_IN_FIXED_VALUE = RegisterName(
    "smartlogger_reactive_pv_power_adjustment_in_fixed_value",
)
SMARTLOGGER_REACTIVE_ESS_POWER_ADJUSTMENT_IN_FIXED_VALUE = RegisterName(
    "smartlogger_reactive_ess_power_adjustment_in_fixed_value",
)
SMARTLOGGER_ACTIVE_PV_POWER = RegisterName("smartlogger_active_pv_power")
SMARTLOGGER_REACTIVE_PV_POWER = RegisterName("smartlogger_reactive_pv_power")
SMARTLOGGER_ACTIVE_ESS_POWER = RegisterName("smartlogger_active_ess_power")
SMARTLOGGER_REACTIVE_ESS_POWER = RegisterName("smartlogger_reactive_ess_power")
SMARTLOGGER_RATED_PV_POWER = RegisterName("smartlogger_rated_pv_power")
SMARTLOGGER_RATED_ESS_POWER = RegisterName("smartlogger_rated_ess_power")
SMARTLOGGER_MAXIMUM_ACTIVE_PV_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_maximum_active_pv_power_adjustment_value",
)
SMARTLOGGER_MAXIMUM_REACTIVE_PV_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_maximum_reactive_pv_power_adjustment_value",
)
SMARTLOGGER_MINIMUM_REACTIVE_PV_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_minimum_reactive_pv_power_adjustment_value",
)
SMARTLOGGER_MAXIMUM_REACTIVE_ESS_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_maximum_reactive_ess_power_adjustment_value",
)
SMARTLOGGER_MINIMUM_REACTIVE_ESS_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_minimum_reactive_ess_power_adjustment_value",
)
SMARTLOGGER_MINIMUM_ACTIVE_POWER_ADJUSTMENT_VALUE = RegisterName("smartlogger_minimum_active_power_adjustment_value")
SMARTLOGGER_ACTIVE_POWER_ADJUSTMENT = RegisterName("smartlogger_active_power_adjustment")
SMARTLOGGER_REACTIVE_POWER_ADJUSTMENT = RegisterName("smartlogger_reactive_power_adjustment")
SMARTLOGGER_ACTIVE_POWER_ADJUSTMENT_TARGET = RegisterName("smartlogger_active_power_adjustment_target")
SMARTLOGGER_REACTIVE_POWER_ADJUSTMENT_TARGET = RegisterName("smartlogger_reactive_power_adjustment_target")
SMARTLOGGER_ACTIVE_POWER_ADJUSTMENT_IN_PERCENTAGE = RegisterName("smartlogger_active_power_adjustment_in_percentage")
SMARTLOGGER_POWER_FACTOR_ADJUSTMENT = RegisterName("smartlogger_power_factor_adjustment")
SMARTLOGGER_ACTIVE_POWER_ADJUSTMENT_HIGHEST_PRIORITY = RegisterName(
    "smartlogger_active_power_adjustment_highest_priority",
)
SMARTLOGGER_REACTIVE_POWER_ADJUSTMENT_HIGHEST_PRIORITY = RegisterName(
    "smartlogger_reactive_power_adjustment_highest_priority",
)
SMARTLOGGER_POWER_SUPPLY_FROM_GRID_TODAY = RegisterName("smartlogger_power_supply_from_grid_today")
SMARTLOGGER_TOTAL_POWER_SUPPLY_FROM_GRID = RegisterName("smartlogger_total_power_supply_from_grid")
SMARTLOGGER_ENERGY_CHARGED_TODAY = RegisterName("smartlogger_energy_charged_today")
SMARTLOGGER_ENERGY_DISCHARGED_TODAY = RegisterName("smartlogger_energy_discharged_today")
SMARTLOGGER_TOTAL_ENERGY_CHARGED = RegisterName("smartlogger_total_energy_charged")
SMARTLOGGER_TOTAL_ENERGY_DISCHARGE_D = RegisterName("smartlogger_total_energy_discharge_d")
SMARTLOGGER_CHARGEABLE_CAPACITY = RegisterName("smartlogger_chargeable_capacity")
SMARTLOGGER_DISCHARGEABLE_CAPACITY = RegisterName("smartlogger_dischargeable_capacity")
SMARTLOGGER_RATED_ESS_CAPACITY = RegisterName("smartlogger_rated_ess_capacity")
SMARTLOGGER_MAXIMUM_ESS_CHARGE_POWER = RegisterName("smartlogger_maximum_ess_charge_power")
SMARTLOGGER_MAXIMUM_ESS_DISCHARGE_POWER = RegisterName("smartlogger_maximum_ess_discharge_power")
SMARTLOGGER_HIGHEST_STABLE_CHARGE_POWER_OF_ESS = RegisterName("smartlogger_highest_stable_charge_power_of_ess")
SMARTLOGGER_HIGHEST_STABLE_DISCHARGE_POWER_OF_ESS = RegisterName("smartlogger_highest_stable_discharge_power_of_ess")
SMARTLOGGER_DC_CURRENT = RegisterName("smartlogger_dc_current")
SMARTLOGGER_SOC = RegisterName("smartlogger_soc")
SMARTLOGGER_SOH = RegisterName("smartlogger_soh")
SMARTLOGGER_SOE = RegisterName("smartlogger_soe")
SMARTLOGGER_RATED_ESS_CAPACITY_IN_AH = RegisterName("smartlogger_rated_ess_capacity_in_ah")
SMARTLOGGER_INPUT_POWER = RegisterName("smartlogger_input_power")
SMARTLOGGER_CO2_REDUCED = RegisterName("smartlogger_co2_reduced")
SMARTLOGGER_ACTIVE_POWER = RegisterName("smartlogger_active_power")
SMARTLOGGER_POWER_FACTOR = RegisterName("smartlogger_power_factor")
SMARTLOGGER_ARRAY_IN_OPERATION = RegisterName("smartlogger_array_in_operation")
SMARTLOGGER_ARRAY_SHUT_DOWN = RegisterName("smartlogger_array_shut_down")
SMARTLOGGER_PV_INVERTER_IN_OPERATION = RegisterName("smartlogger_pv_inverter_in_operation")
SMARTLOGGER_PV_INVERTER_SHUT_DOWN = RegisterName("smartlogger_pv_inverter_shut_down")
SMARTLOGGER_ESS_PCS_IN_OPERATION = RegisterName("smartlogger_ess_pcs_in_operation")
SMARTLOGGER_ESS_PCS_SHUT_DOWN = RegisterName("smartlogger_ess_pcs_shut_down")
SMARTLOGGER_PLANT_STATUS_QINGHAI = RegisterName("smartlogger_plant_status_qinghai")
SMARTLOGGER_PLANT_STATUS_SHAANXI = RegisterName("smartlogger_plant_status_shaanxi")
SMARTLOGGER_PLANT_STATUS = RegisterName("smartlogger_plant_status")
SMARTLOGGER_REACTIVE_POWER = RegisterName("smartlogger_reactive_power")
SMARTLOGGER_CO2_REDUCED_TOTAL = RegisterName("smartlogger_co2_reduced_total")
SMARTLOGGER_DC_CURRENT_2 = RegisterName("smartlogger_dc_current_2")
SMARTLOGGER_TOTAL_ENERGY_YIELD = RegisterName("smartlogger_total_energy_yield")
SMARTLOGGER_YIELD_TODAY = RegisterName("smartlogger_yield_today")
SMARTLOGGER_TODAYS_POWER_GENERATION_HOURS = RegisterName("smartlogger_todays_power_generation_hours")
SMARTLOGGER_PLANT_STATUS_GANSU = RegisterName("smartlogger_plant_status_gansu")
SMARTLOGGER_PLANT_STATUS_NINGXIA = RegisterName("smartlogger_plant_status_ningxia")
SMARTLOGGER_ACTIVE_ALARM_SEQUENCE_NUMBER = RegisterName("smartlogger_active_alarm_sequence_number")
SMARTLOGGER_HISTORICAL_ALARM_SEQUENCE_NUMBER = RegisterName("smartlogger_historical_alarm_sequence_number")
SMARTLOGGER_PHASE_A_CURRENT_OF_GRID = RegisterName("smartlogger_phase_a_current_of_grid")
SMARTLOGGER_PHASE_B_CURRENT_OF_GRID = RegisterName("smartlogger_phase_b_current_of_grid")
SMARTLOGGER_PHASE_C_CURRENT_OF_GRID = RegisterName("smartlogger_phase_c_current_of_grid")
SMARTLOGGER_A_B_LINE_VOLTAGE_OF_GRID = RegisterName("smartlogger_a_b_line_voltage_of_grid")
SMARTLOGGER_B_C_LINE_VOLTAGE_OF_GRID = RegisterName("smartlogger_b_c_line_voltage_of_grid")
SMARTLOGGER_C_A_LINE_VOLTAGE_OF_GRID = RegisterName("smartlogger_c_a_line_voltage_of_grid")
SMARTLOGGER_STATUS_INFORMATION = RegisterName("smartlogger_status_information")
SMARTLOGGER_RESERVED = RegisterName("smartlogger_reserved")
SMARTLOGGER_INVERTER_EFFICIENCY = RegisterName("smartlogger_inverter_efficiency")
SMARTLOGGER_MAXIMUM_REACTIVE_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_maximum_reactive_power_adjustment_value",
)
SMARTLOGGER_MINIMUM_REACTIVE_POWER_ADJUSTMENT_VALUE = RegisterName(
    "smartlogger_minimum_reactive_power_adjustment_value",
)
SMARTLOGGER_MAXIMUM_ACTIVE_POWER_ADJUSTMENT_VALUE = RegisterName("smartlogger_maximum_active_power_adjustment_value")
SMARTLOGGER_LOCKING_STATUS = RegisterName("smartlogger_locking_status")
SMARTLOGGER_DI_GROUP_STATE = RegisterName("smartlogger_di_group_state")
SMARTLOGGER_EQUIPMENT_SERIAL_NUMBER_ESN = RegisterName("smartlogger_equipment_serial_number_esn")
SMARTLOGGER_SYSTEM_RESET = RegisterName("smartlogger_system_reset")
SMARTLOGGER_FAST_DEVICE_ACCESS = RegisterName("smartlogger_fast_device_access")
SMARTLOGGER_DEVICE_OPERATION = RegisterName("smartlogger_device_operation")
SMARTLOGGER_DEVICE_ACCESS_STATUS = RegisterName("smartlogger_device_access_status")
SMARTLOGGER_ACTIVE_POWER_CONTROL_MODE = RegisterName("smartlogger_active_power_control_mode")
SMARTLOGGER_ACTIVE_POWER_SCHEDULING_TARGET_VALUE = RegisterName("smartlogger_active_power_scheduling_target_value")
SMARTLOGGER_REACTIVE_POWER_CONTROL_MODE = RegisterName("smartlogger_reactive_power_control_mode")
SMARTLOGGER_REACTIVE_POWER_SCHEDULING_CURVE_MODE = RegisterName("smartlogger_reactive_power_scheduling_curve_mode")
SMARTLOGGER_REACTIVE_POWER_SCHEDULING_TARGET_VALUE = RegisterName("smartlogger_reactive_power_scheduling_target_value")
SMARTLOGGER_ACTIVE_POWER_SCHEDULING_IN_PERCENTAGE = RegisterName("smartlogger_active_power_scheduling_in_percentage")
SMARTLOGGER_CO2_EMISSION_REDUCTION_COEFFICIENT = RegisterName("smartlogger_co2_emission_reduction_coefficient")
SMARTLOGGER_ACTIVE_POWER_CONTROL_MODE_PLANT = RegisterName("smartlogger_active_power_control_mode_plant")
SMARTLOGGER_PV_MODULE_CAPACITY = RegisterName("smartlogger_pv_module_capacity")
SMARTLOGGER_RATED_PLANT_CAPACITY = RegisterName("smartlogger_rated_plant_capacity")
SMARTLOGGER_TOTAL_RATED_CAPACITY_OF_GRID_TIED_INVERTERS = RegisterName(
    "smartlogger_total_rated_capacity_of_grid_tied_inverters",
)
SMARTLOGGER_CONVERSION_COEFFICIENT = RegisterName("smartlogger_conversion_coefficient")
SMARTLOGGER_COMMUNICATION_STATUS = RegisterName("smartlogger_communication_status")
SMARTLOGGER_SHUT_DOWN_ARRAY_UPON_COMMUNICATION_TIMEOUT = RegisterName(
    "smartlogger_shut_down_array_upon_communication_timeout",
)
SMARTLOGGER_TIME_FOR_COMMUNICATION_EXCEPTION_DETECTION = RegisterName(
    "smartlogger_time_for_communication_exception_detection",
)
SMARTLOGGER_START_UP_ARRAY_UPON_COMMUNICATION_RECOVERY = RegisterName(
    "smartlogger_start_up_array_upon_communication_recovery",
)
SMARTLOGGER_SYSTEM_TIME_YEAR = RegisterName("smartlogger_system_time_year")
SMARTLOGGER_SYSTEM_TIME_MONTH = RegisterName("smartlogger_system_time_month")
SMARTLOGGER_SYSTEM_TIME_DAY = RegisterName("smartlogger_system_time_day")
SMARTLOGGER_SYSTEM_TIME_HOUR = RegisterName("smartlogger_system_time_hour")
SMARTLOGGER_SYSTEM_TIME_MINUTE = RegisterName("smartlogger_system_time_minute")
SMARTLOGGER_SYSTEM_TIME_SECOND = RegisterName("smartlogger_system_time_second")
SMARTLOGGER_CURRENT_ERROR_DURING_SCANNING = RegisterName("smartlogger_current_error_during_scanning")
SMARTLOGGER_WORKING_MODE = RegisterName("smartlogger_working_mode")
SMARTLOGGER_THE_ACTIVE_POWER_GRADIENT_REGISTER = RegisterName("smartlogger_the_active_power_gradient_register")
SMARTLOGGER_INSPECTION_CONTROL = RegisterName("smartlogger_inspection_control")
SMARTLOGGER_I_V_CURVE_SCANNING = RegisterName("smartlogger_i_v_curve_scanning")
SMARTLOGGER_REACTIVE_POWER_CONTROL_MODE_SUBARRAY = RegisterName("smartlogger_reactive_power_control_mode_subarray")
SMARTLOGGER_ARRAY_BLACK_START = RegisterName("smartlogger_array_black_start")
SMARTLOGGER_ARRAY_BLACK_START_STATUS = RegisterName("smartlogger_array_black_start_status")
SMARTLOGGER_PV_ARRAY_PCS_WORKING_MODE = RegisterName("smartlogger_pv_array_pcs_working_mode")
SMARTLOGGER_VOLTAGE_ADJUSTMENT_VALUE_FOR_VSG_SYNCHRONOUS_CONTROL = RegisterName(
    "smartlogger_voltage_adjustment_value_for_vsg_synchronous_control",
)
SMARTLOGGER_FREQUENCY_ADJUSTMENT_VALUE_FOR_VSG_SYNCHRONOUS_CONTROL = RegisterName(
    "smartlogger_frequency_adjustment_value_for_vsg_synchronous_control",
)
SMARTLOGGER_POWER_ON_THE_PCS_OF_THE_SUBARRAY = RegisterName("smartlogger_power_on_the_pcs_of_the_subarray")
SMARTLOGGER_SHUT_DOWN_THE_PCS_OF_THE_SUBARRAY = RegisterName("smartlogger_shut_down_the_pcs_of_the_subarray")
SMARTLOGGER_SUBARRAY_PV_INVERTER_MICROGRID_ADAPTABILITY = RegisterName(
    "smartlogger_subarray_pv_inverter_microgrid_adaptability",
)
SMARTLOGGER_ALARM_1 = RegisterName("smartlogger_alarm_1")
SMARTLOGGER_ALARM_2 = RegisterName("smartlogger_alarm_2")
SMARTLOGGER_ALARM_3 = RegisterName("smartlogger_alarm_3")
SMARTLOGGER_ALARM_4 = RegisterName("smartlogger_alarm_4")
SMARTLOGGER_ALARM_5 = RegisterName("smartlogger_alarm_5")
SMARTLOGGER_ALARM_6 = RegisterName("smartlogger_alarm_6")
SMARTLOGGER_ALARM_7 = RegisterName("smartlogger_alarm_7")

SMARTLOGGER_EXTERNAL_METER_PHASE_A_VOLTAGE = RegisterName("smartlogger_external_meter_phase_a_voltage")
SMARTLOGGER_EXTERNAL_METER_PHASE_B_VOLTAGE = RegisterName("smartlogger_external_meter_phase_b_voltage")
SMARTLOGGER_EXTERNAL_METER_PHASE_C_VOLTAGE = RegisterName("smartlogger_external_meter_phase_c_voltage")
SMARTLOGGER_EXTERNAL_METER_A_B_LINE_VOLTAGE = RegisterName("smartlogger_external_meter_a_b_line_voltage")
SMARTLOGGER_EXTERNAL_METER_B_C_LINE_VOLTAGE = RegisterName("smartlogger_external_meter_b_c_line_voltage")
SMARTLOGGER_EXTERNAL_METER_C_A_LINE_VOLTAGE = RegisterName("smartlogger_external_meter_c_a_line_voltage")
SMARTLOGGER_EXTERNAL_METER_PHASE_A_CURRENT = RegisterName("smartlogger_external_meter_phase_a_current")
SMARTLOGGER_EXTERNAL_METER_PHASE_B_CURRENT = RegisterName("smartlogger_external_meter_phase_b_current")
SMARTLOGGER_EXTERNAL_METER_PHASE_C_CURRENT = RegisterName("smartlogger_external_meter_phase_c_current")
SMARTLOGGER_EXTERNAL_METER_ACTIVE_POWER = RegisterName("smartlogger_external_meter_active_power")
SMARTLOGGER_EXTERNAL_METER_REACTIVE_POWER = RegisterName("smartlogger_external_meter_reactive_power")
SMARTLOGGER_EXTERNAL_METER_ACTIVE_ELECTRICITY = RegisterName("smartlogger_external_meter_active_electricity")
SMARTLOGGER_EXTERNAL_METER_POWER_FACTOR = RegisterName("smartlogger_external_meter_power_factor")
SMARTLOGGER_EXTERNAL_METER_REACTIVE_ELECTRICITY = RegisterName("smartlogger_external_meter_reactive_electricity")
SMARTLOGGER_EXTERNAL_METER_APPARENT_POWER = RegisterName("smartlogger_external_meter_apparent_power")
SMARTLOGGER_EXTERNAL_METER_POSITIVE_ACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_positive_active_electricity",
)
SMARTLOGGER_EXTERNAL_METER_POSITIVE_REACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_positive_reactive_electricity",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_POSITIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_1 = RegisterName(
    "smartlogger_external_meter_electricity_in_positive_active_electricity_price_segment_1",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_POSITIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_2 = RegisterName(
    "smartlogger_external_meter_electricity_in_positive_active_electricity_price_segment_2",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_POSITIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_3 = RegisterName(
    "smartlogger_external_meter_electricity_in_positive_active_electricity_price_segment_3",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_POSITIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_4 = RegisterName(
    "smartlogger_external_meter_electricity_in_positive_active_electricity_price_segment_4",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_NEGATIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_1 = RegisterName(
    "smartlogger_external_meter_electricity_in_negative_active_electricity_price_segment_1",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_NEGATIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_2 = RegisterName(
    "smartlogger_external_meter_electricity_in_negative_active_electricity_price_segment_2",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_NEGATIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_3 = RegisterName(
    "smartlogger_external_meter_electricity_in_negative_active_electricity_price_segment_3",
)
SMARTLOGGER_EXTERNAL_METER_ELECTRICITY_IN_NEGATIVE_ACTIVE_ELECTRICITY_PRICE_SEGMENT_4 = RegisterName(
    "smartlogger_external_meter_electricity_in_negative_active_electricity_price_segment_4",
)
SMARTLOGGER_EXTERNAL_METER_CUSTOM_1 = RegisterName("smartlogger_external_meter_custom_1")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_2 = RegisterName("smartlogger_external_meter_custom_2")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_3 = RegisterName("smartlogger_external_meter_custom_3")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_4 = RegisterName("smartlogger_external_meter_custom_4")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_5 = RegisterName("smartlogger_external_meter_custom_5")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_6 = RegisterName("smartlogger_external_meter_custom_6")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_7 = RegisterName("smartlogger_external_meter_custom_7")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_8 = RegisterName("smartlogger_external_meter_custom_8")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_9 = RegisterName("smartlogger_external_meter_custom_9")
SMARTLOGGER_EXTERNAL_METER_CUSTOM_10 = RegisterName("smartlogger_external_meter_custom_10")
SMARTLOGGER_EXTERNAL_METER_PHASE_A_ACTIVE_POWER = RegisterName("smartlogger_external_meter_phase_a_active_power")
SMARTLOGGER_EXTERNAL_METER_PHASE_B_ACTIVE_POWER = RegisterName("smartlogger_external_meter_phase_b_active_power")
SMARTLOGGER_EXTERNAL_METER_PHASE_C_ACTIVE_POWER = RegisterName("smartlogger_external_meter_phase_c_active_power")
SMARTLOGGER_EXTERNAL_METER_TOTAL_ACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_total_active_electricity",
)
SMARTLOGGER_EXTERNAL_METER_TOTAL_REACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_total_reactive_electricity",
)
SMARTLOGGER_EXTERNAL_METER_NEGATIVE_ACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_negative_active_electricity",
)
SMARTLOGGER_EXTERNAL_METER_NEGATIVE_REACTIVE_ELECTRICITY = RegisterName(
    "smartlogger_external_meter_negative_reactive_electricity",
)
SMARTLOGGER_EXTERNAL_METER_POSITIVE_ACTIVE_ELECTRICITY_TOTAL = RegisterName(
    "smartlogger_external_meter_positive_active_electricity_total",
)
SMARTLOGGER_EXTERNAL_METER_POSITIVE_REACTIVE_ELECTRICITY_TOTAL = RegisterName(
    "smartlogger_external_meter_positive_reactive_electricity_total",
)

# SmartLogger Public Registers (Section 2.4, registers 65521-65534)
SMARTLOGGER_DEVICE_LIST_CHANGE = RegisterName("smartlogger_device_list_change")
SMARTLOGGER_DEVICE_NAME = RegisterName("smartlogger_device_name")
SMARTLOGGER_DEVICE_CONNECTION_STATUS = RegisterName("smartlogger_device_connection_status")

# Undocumented LUNA2000-S1 Pack 4 registers
STORAGE_UNIT_1_BATTERY_PACK_4_SERIAL_NUMBER = RegisterName("storage_unit_1_battery_pack_4_serial_number")
"""Serial number of LUNA2000 Unit 1 Battery Pack 4 (LUNA2000-S1 high capacity)."""
STORAGE_UNIT_1_BATTERY_PACK_4_FIRMWARE_VERSION = RegisterName("storage_unit_1_battery_pack_4_firmware_version")
"""Firmware version of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_WORKING_STATUS = RegisterName("storage_unit_1_battery_pack_4_working_status")
"""Working/running status of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_STATE_OF_CAPACITY = RegisterName("storage_unit_1_battery_pack_4_state_of_capacity")
"""State of Charge (SOC, 0.1%) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_SOH_CALIBRATION_STATUS = RegisterName(
    "storage_unit_1_battery_pack_4_soh_calibration_status",
)
"""State of Health (SOH) calibration status of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_CHARGE_DISCHARGE_POWER = RegisterName(
    "storage_unit_1_battery_pack_4_charge_discharge_power",
)
"""Real-time charge/discharge power (W, signed) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_VOLTAGE = RegisterName("storage_unit_1_battery_pack_4_voltage")
"""Terminal voltage (0.1 V) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_TOTAL_DISCHARGE = RegisterName("storage_unit_1_battery_pack_4_total_discharge")
"""Accumulated total discharge energy (0.01 kWh) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_MAXIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_4_maximum_temperature")
"""Maximum cell temperature (0.1 °C) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_MINIMUM_TEMPERATURE = RegisterName("storage_unit_1_battery_pack_4_minimum_temperature")
"""Minimum cell temperature (0.1 °C) of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_BATTERY_PACK_4_MODEL_NAME = RegisterName("storage_unit_1_battery_pack_4_model_name")
"""Model name string of LUNA2000 Unit 1 Battery Pack 4."""
STORAGE_UNIT_1_PACK_4_NO = RegisterName("storage_unit_1_pack_4_no")
"""Configured sequence number of LUNA2000 Unit 1 Battery Pack 4."""

# Battery Pack Model Names
STORAGE_UNIT_1_BATTERY_PACK_1_MODEL_NAME = RegisterName("storage_unit_1_battery_pack_1_model_name")
"""Model name string of Storage Unit 1 Battery Pack 1."""
STORAGE_UNIT_1_BATTERY_PACK_2_MODEL_NAME = RegisterName("storage_unit_1_battery_pack_2_model_name")
"""Model name string of Storage Unit 1 Battery Pack 2."""
STORAGE_UNIT_1_BATTERY_PACK_3_MODEL_NAME = RegisterName("storage_unit_1_battery_pack_3_model_name")
"""Model name string of Storage Unit 1 Battery Pack 3."""
STORAGE_UNIT_2_BATTERY_PACK_1_MODEL_NAME = RegisterName("storage_unit_2_battery_pack_1_model_name")
"""Model name string of Storage Unit 2 Battery Pack 1."""
STORAGE_UNIT_2_BATTERY_PACK_2_MODEL_NAME = RegisterName("storage_unit_2_battery_pack_2_model_name")
"""Model name string of Storage Unit 2 Battery Pack 2."""
STORAGE_UNIT_2_BATTERY_PACK_3_MODEL_NAME = RegisterName("storage_unit_2_battery_pack_3_model_name")
"""Model name string of Storage Unit 2 Battery Pack 3."""

# Storage Unit Connection & Cloud Registration
STORAGE_UNIT_1_CONNECT_STATUS = RegisterName("storage_unit_1_connect_status")
"""Physical/logical connection state of Storage Unit 1."""
STORAGE_UNIT_2_CONNECT_STATUS = RegisterName("storage_unit_2_connect_status")
"""Physical/logical connection state of Storage Unit 2."""
STORAGE_UNIT_1_REGISTER_CODE = RegisterName("storage_unit_1_register_code")
"""Registration code of Storage Unit 1."""
STORAGE_UNIT_2_REGISTER_CODE = RegisterName("storage_unit_2_register_code")
"""Registration code of Storage Unit 2."""

# Plant & Inverter Maintenance/Control Registers
DONGLE_SCENARIO_STATUS = RegisterName("dongle_scenario_status")
"""SDongle networking/operating scenario status word."""
INVERTER_ACTIVATION_STATUS = RegisterName("inverter_activation_status")
"""Inverter activation / warranty status word."""
AFCI_SELF_CHECK = RegisterName("afci_self_check")
"""Trigger AFCI manual arc self-test (write 1)."""
AFCI_SC_REGISTER_V3 = RegisterName("afci_sc_register_v3")
"""AFCI self-check control register for V3 hardware."""
ALARM_CLEARANCE = RegisterName("alarm_clearance")
"""Clear alarms on V1/V2 SUN2000 inverters (write 1 to 42726).

The V3 meaning of 42726 is unconfirmed. V3 clears alarms by writing 0 to 45005.
"""
HISTORICAL_GENERATION_CLEARANCE = RegisterName("historical_generation_clearance")
"""Clear historical energy yield data (40239), older SUN2000 protocol versions (V1/V2) only. Not writable.

On V3 inverters (for example the SUN2000-12K-MAP0) the FusionSolar app's register table defines 40239 as
"Reactive power (kvar)", an I32 read/write setting, and clears the energy history by writing 0 to 45010. The library
cannot tell the protocol versions apart, so it refuses to write this register.
"""
CLEAR_PERFORMANCE_DATA = RegisterName("clear_performance_data")
"""Clear logged performance statistics on a SmartLogger (43677).

The V3 inverter meaning of 43677 is unconfirmed. The V3 inverter's clear-all-data command is at 45223.
"""
RESTORE_DEFAULT_SETTINGS = RegisterName("restore_default_settings")
"""Restore SmartLogger settings to factory defaults (43676).

The V3 inverter meaning of 43676 is unconfirmed. The V3 inverter's factory-reset command is at 45000.
"""

# Inverter Grid & Protection Parameters
GRID_OUTPUT_MODE = RegisterName("grid_output_mode")
"""Grid output wiring topology (e.g. 3-phase 4-wire, single phase)."""
ISLANDING_PROTECTION = RegisterName("islanding_protection")
"""Active islanding protection enable/disable in the V1/V2 SUN2000 map.

On V3, 42002 sets the voltage level for custom grid code 304.
Not writable: V3 uses this address for a different setting, and the library cannot distinguish V1/V2 from V3.
"""
INSULATION_RESISTANCE_PROTECTION_THRESHOLD = RegisterName("insulation_resistance_protection_threshold")
"""Insulation resistance protection threshold (0.01 MOhm), older protocol versions.

On V3 inverters 42003 is the frequency level: do not write it there. INSULATION_RESISTANCE_PROTECTION_THRESHOLD_V3
(42097) reads the threshold.
"""
COMMUNICATION_INTERRUPT_SHUTDOWN = RegisterName("communication_interrupt_shutdown")
"""Automatic inverter shutdown on communication loss in the V1/V2 SUN2000 map.

On V3, 42114 is the fault ride-through gradient K1. Communication-loss shutdown is at 42063.
Not writable: V3 uses this address for a different setting, and the library cannot distinguish V1/V2 from V3.
"""
COMMUNICATION_RESUME_STARTUP = RegisterName("communication_resume_startup")
"""Automatic inverter startup when communication resumes in the V1/V2 SUN2000 map.

On V3, 42115 is V-phase grounded detection. Communication-resume startup is at 42064.
Not writable: V3 uses this address for a different setting, and the library cannot distinguish V1/V2 from V3.
"""
INNER_PID_RUNNING_MODE = RegisterName("inner_pid_running_mode")
"""Built-in PID module operation mode in the V1/V2 SUN2000 definition.

On V3, 42181 is an unnamed voltage setting (I16, gain 10). The built-in PID mode is at 42180.
Not writable: V3 uses this address for a different setting, and the library cannot distinguish V1/V2 from V3.
"""
INNER_PID_COMPENSATION_DIRECTION = RegisterName("inner_pid_compensation_direction")
"""Built-in PID voltage offset compensation direction (PV- or PV+)."""
AUTO_START_RECOVERY = RegisterName("auto_start_recovery")
"""Automatic restart on fault recovery."""
AFCI_MODE = RegisterName("afci_mode")
"""AFCI (Arc Fault Circuit Interrupter) operation mode, older protocol versions.

On V3 inverters 42730 starts an AFCI inspection: do not write it there. AFCI_ENABLED (42073) reads whether AFCI is
enabled.
"""
OFF_GRID_MODE = RegisterName("off_grid_mode")
"""Whether the inverter's off-grid (backup) mode is enabled (42045).

Gated by FeatureMask30308.BACKUP_OFF_GRID_SWITCHING.
"""
AFCI_ENABLED = RegisterName("afci_enabled")
"""Whether arc-fault detection (AFCI) is enabled (V3, register 42073). Gated by FeatureMask30309.AFCI."""
INSULATION_RESISTANCE_PROTECTION_THRESHOLD_V3 = RegisterName("insulation_resistance_protection_threshold_v3")
"""Insulation resistance protection threshold (V3, register 42097, MOhm). Gated by FeatureMask30310."""

# Energy Storage (ESS)
STORAGE_HEATING_STATUS = RegisterName("storage_heating_status")
"""Energy storage battery heating film status."""

# SDongle 4G & Communication Settings
SDONGLE_4G_NETWORK_MODE = RegisterName("sdongle_4g_network_mode")
"""SDongle 4G cellular network selection mode (4G/3G/2G auto, 2G only, etc.)."""
SDONGLE_4G_APN_MODE = RegisterName("sdongle_4g_apn_mode")
"""SDongle 4G APN configuration mode (automatic vs manual)."""
SDONGLE_4G_AUTHENTICATION_TYPE = RegisterName("sdongle_4g_authentication_type")
"""SDongle 4G APN authentication protocol (PAP, CHAP, etc.)."""
SDONGLE_4G_MONTHLY_PACKAGE_TRAFFIC = RegisterName("sdongle_4g_monthly_package_traffic")
"""SDongle 4G monthly data traffic plan allowance (MB)."""
SDONGLE_4G_APN = RegisterName("sdongle_4g_apn")
"""SDongle 4G Access Point Name (APN) string."""
SDONGLE_4G_DIAL_NUMBER = RegisterName("sdongle_4g_dial_number")
"""SDongle 4G dialing string."""
SDONGLE_4G_USER_NAME = RegisterName("sdongle_4g_user_name")
"""SDongle 4G APN username string."""
SDONGLE_4G_SIGNAL_STRENGTH = RegisterName("sdongle_4g_signal_strength")
"""SDongle 4G cellular reception signal quality."""
SDONGLE_4G_MODULE_STATUS = RegisterName("sdongle_4g_module_status")
"""SDongle 4G SIM card and modem operational status."""
SDONGLE_PLC_BAUD_RATE = RegisterName("sdongle_plc_baud_rate")
"""SDongle PLC (Power Line Communication) baud rate (bps)."""

# Grid Power Scheduling & Solar Plant
ACTIVE_POWER_LIMITATION_MODE = RegisterName("active_power_limitation_mode")
"""Grid active power export limitation evaluation mode (total vs per-phase)."""
ACTIVE_POWER_ADJUSTMENT_PERIOD = RegisterName("active_power_adjustment_period")
"""Active power adjustment period (0.1 s)."""
ACTIVE_POWER_MAX_PROTECTION_TIME = RegisterName("active_power_max_protection_time")
"""Active power maximum protection duration time (0.1 s)."""
ACTIVE_POWER_CONTROL_HYSTERESIS = RegisterName("active_power_control_hysteresis")
"""Active power control hysteresis / deadband (0.001 kW)."""
ACTIVE_POWER_FAIL_SAFE_THRESHOLD = RegisterName("active_power_fail_safe_threshold")
"""Active power limitation threshold when communication fails (0.1 %)."""
REACTIVE_POWER_CONTROL_MODE = RegisterName("reactive_power_control_mode")
"""Grid reactive power control scheduling mode (no output, dispatch, PF control)."""
REACTIVE_POWER_TARGET_POWER_FACTOR = RegisterName("reactive_power_target_power_factor")
"""Grid target power factor cos phi (0.001)."""
REACTIVE_POWER_ADJUSTMENT_PERIOD = RegisterName("reactive_power_adjustment_period")
"""Reactive power adjustment period (0.1 s)."""
REACTIVE_POWER_FAIL_SAFE_THRESHOLD = RegisterName("reactive_power_fail_safe_threshold")
"""Reactive power factor threshold when communication fails (0.001)."""
PV_PLANT_AC_CAPACITY = RegisterName("pv_plant_ac_capacity")
"""Total AC rated active capacity of the solar plant (0.001 kW)."""
PV_PLANT_DC_CAPACITY = RegisterName("pv_plant_dc_capacity")
"""Total DC rated capacity of the solar plant (0.001 kW)."""
PV_PLANT_ID = RegisterName("pv_plant_id")
"""Solar PV plant identifier string."""
PV_PLANT_REMOTE_OUTPUT_CONTROL_SERVER = RegisterName("pv_plant_remote_output_control_server")
"""Remote active power output control server address."""
PV_PLANT_OUTPUT_CONTROL_DURATION = RegisterName("pv_plant_output_control_duration")
"""Active power output control duration time (min)."""

# Power Meter
POWER_METER_POWER_DIRECTION = RegisterName("power_meter_power_direction")
"""Power meter CT installation / power flow direction (forward vs reverse)."""

# SmartLogger
SMARTLOGGER_EMI_OPERATION_MODE = RegisterName("smartlogger_emi_operation_mode")
"""SmartLogger environmental monitoring instrument (EMI) operating mode (master vs slave)."""
SMARTLOGGER_SOFTWARE_PACKAGE_NAME = RegisterName("smartlogger_software_package_name")
"""SmartLogger installed software package name string."""

# SmartGuard
# Not part of the public Modbus interface definitions. Taken from the SmartGuard pages of the FusionSolar app and
# verified on a SmartGuard-63A-T0 behind an EMMA (Modbus unit ID 2).
SMARTGUARD_SOFTWARE_VERSION = RegisterName("smartguard_software_version")
"""Software version string of the SmartGuard."""
SMARTGUARD_PHASE_TYPE = RegisterName("smartguard_phase_type")
"""Single-phase or three-phase SmartGuard (see SmartGuardPhaseType)."""
SMARTGUARD_FEATURE_MASK = RegisterName("smartguard_feature_mask")
"""Feature mask. The app only offers the manual on/off-grid switchover when bit 0 is set."""
SMARTGUARD_GRID_VOLTAGE = RegisterName("smartguard_grid_voltage")
"""Grid voltage at the SmartGuard (single-phase models)."""
SMARTGUARD_GRID_PHASE_A_VOLTAGE = RegisterName("smartguard_grid_phase_a_voltage")
"""Grid phase A voltage at the SmartGuard (three-phase models)."""
SMARTGUARD_GRID_PHASE_B_VOLTAGE = RegisterName("smartguard_grid_phase_b_voltage")
"""Grid phase B voltage at the SmartGuard (three-phase models)."""
SMARTGUARD_GRID_PHASE_C_VOLTAGE = RegisterName("smartguard_grid_phase_c_voltage")
"""Grid phase C voltage at the SmartGuard (three-phase models)."""
SMARTGUARD_STATUS = RegisterName("smartguard_status")
"""Running status of the SmartGuard (see SmartGuardStatus): on-grid, off-grid, bypassed, ..."""
SMARTGUARD_GENERATOR_VOLTAGE = RegisterName("smartguard_generator_voltage")
"""Generator voltage (single-phase models)."""
SMARTGUARD_GENERATOR_PHASE_A_VOLTAGE = RegisterName("smartguard_generator_phase_a_voltage")
"""Generator phase A voltage (three-phase models)."""
SMARTGUARD_GENERATOR_PHASE_B_VOLTAGE = RegisterName("smartguard_generator_phase_b_voltage")
"""Generator phase B voltage (three-phase models)."""
SMARTGUARD_GENERATOR_PHASE_C_VOLTAGE = RegisterName("smartguard_generator_phase_c_voltage")
"""Generator phase C voltage (three-phase models)."""
SMARTGUARD_INTERNAL_TEMPERATURE = RegisterName("smartguard_internal_temperature")
"""Internal ambient temperature of the SmartGuard."""
SMARTGUARD_BACKUP_LOAD_VOLTAGE = RegisterName("smartguard_backup_load_voltage")
"""Voltage on the backup load port (single-phase models)."""
SMARTGUARD_BACKUP_LOAD_PHASE_A_VOLTAGE = RegisterName("smartguard_backup_load_phase_a_voltage")
"""Phase A voltage on the backup load port (three-phase models)."""
SMARTGUARD_BACKUP_LOAD_PHASE_B_VOLTAGE = RegisterName("smartguard_backup_load_phase_b_voltage")
"""Phase B voltage on the backup load port (three-phase models)."""
SMARTGUARD_BACKUP_LOAD_PHASE_C_VOLTAGE = RegisterName("smartguard_backup_load_phase_c_voltage")
"""Phase C voltage on the backup load port (three-phase models)."""
SMARTGUARD_GRID_SWITCHOVER = RegisterName("smartguard_grid_switchover")
"""Manual switchover command, write-only (see SmartGuardGridSwitchover).

Writing OFF_GRID moves the backup loads to the inverter/battery; writing ON_GRID moves them back to the grid. Confirm
the result with SMARTGUARD_STATUS: the FusionSolar app polls it every second for up to 30 s and expects 2, 3 or 4 after
switching off-grid and 1 after switching back. The app only offers OFF_GRID when the status is ON_GRID, and ON_GRID
when the status is one of the off-grid states.
"""


# LUNA2000 battery pack health. From the battery module page of the FusionSolar app; verified on a LUNA2000-S1 behind a
# SUN2000-12K-MAP0.
STORAGE_UNIT_1_BATTERY_PACK_1_STATE_OF_HEALTH = RegisterName("storage_unit_1_battery_pack_1_state_of_health")
"""State of health of battery unit 1, pack 1 (%)."""
STORAGE_UNIT_1_BATTERY_PACK_2_STATE_OF_HEALTH = RegisterName("storage_unit_1_battery_pack_2_state_of_health")
"""State of health of battery unit 1, pack 2 (%)."""
STORAGE_UNIT_1_BATTERY_PACK_3_STATE_OF_HEALTH = RegisterName("storage_unit_1_battery_pack_3_state_of_health")
"""State of health of battery unit 1, pack 3 (%)."""
STORAGE_UNIT_1_BATTERY_PACK_1_HEATING_STATUS = RegisterName("storage_unit_1_battery_pack_1_heating_status")
"""Heating status of battery unit 1, pack 1 (see BatteryPackHeatingStatus)."""
STORAGE_UNIT_1_BATTERY_PACK_2_HEATING_STATUS = RegisterName("storage_unit_1_battery_pack_2_heating_status")
"""Heating status of battery unit 1, pack 2 (see BatteryPackHeatingStatus)."""
STORAGE_UNIT_1_BATTERY_PACK_3_HEATING_STATUS = RegisterName("storage_unit_1_battery_pack_3_heating_status")
"""Heating status of battery unit 1, pack 3 (see BatteryPackHeatingStatus)."""
STORAGE_ESTIMATED_BACKUP_TIME = RegisterName("storage_estimated_backup_time")
"""Estimated backup time on battery (min). Unknown (None) when the inverter cannot estimate it."""

# EMMA status and alarm counts. Not part of the public SmartHEMS Modbus interface definitions; taken from the EMMA home
# page of the FusionSolar app and verified on an EMMA-A02 (SmartHEMS V100R025C00SPC142).
EMMA_SYSTEM_STATE = RegisterName("emma_system_state")
"""Grid state of the EMMA system (see EmmaSystemState): on-grid, off-grid, or standby/exception."""
EMMA_ACTIVE_ALARMS_CRITICAL = RegisterName("emma_active_alarms_critical")
"""Number of active critical alarms in the EMMA system (all devices it manages)."""
EMMA_ACTIVE_ALARMS_MAJOR = RegisterName("emma_active_alarms_major")
"""Number of active major alarms in the EMMA system."""
EMMA_ACTIVE_ALARMS_MINOR = RegisterName("emma_active_alarms_minor")
"""Number of active minor alarms in the EMMA system."""
EMMA_ACTIVE_ALARMS_WARNING = RegisterName("emma_active_alarms_warning")
"""Number of active warnings in the EMMA system."""

# SmartLoad
# A load switched by the EMMA (e.g. its DO port or a smart switch), configured in the FusionSolar app. The EMMA lists it
# in its device list with product type "SmartLoad" and an own Modbus unit ID (38 on the tested EMMA-A02). Not part of
# the public Modbus interface definitions; values compared with the FusionSolar app on an EMMA-A02 V100R025C00SPC142.
SMARTLOAD_NAME = RegisterName("smartload_name")
"""Device name as set in the FusionSolar app (UTF-8)."""
SMARTLOAD_SWITCH_STATUS = RegisterName("smartload_switch_status")
"""Whether the load is currently switched on."""
SMARTLOAD_RATED_POWER = RegisterName("smartload_rated_power")
"""Rated power of the load as set in the FusionSolar app."""
SMARTLOAD_CONTROL_MODE = RegisterName("smartload_control_mode")
"""Whether the EMMA switches the load automatically or it was switched by hand (see SmartLoadControlMode)."""
SMARTLOAD_SWITCH = RegisterName("smartload_switch")
"""Switch the load on or off (see SmartLoadSwitch). The resulting state is reported in SMARTLOAD_SWITCH_STATUS."""
SMARTLOAD_MIN_SWITCHING_INTERVAL = RegisterName("smartload_min_switching_interval")
"""Minimum interval between switching the load on and off."""
SMARTLOAD_OFF_GRID_MODE = RegisterName("smartload_off_grid_mode")
"""How the load is supplied while off-grid (see SmartLoadOffGridMode)."""
SMARTLOAD_OFF_GRID_RESUME_SOC = RegisterName("smartload_off_grid_resume_soc")
"""Battery mode: SOC at which the battery resumes supplying the load."""
SMARTLOAD_OFF_GRID_STOP_SOC = RegisterName("smartload_off_grid_stop_soc")
"""Battery mode: SOC below which the battery stops supplying the load."""
SMARTLOAD_OFF_GRID_AUTO_CONTROL = RegisterName("smartload_off_grid_auto_control")
"""Whether the load is controlled automatically while off-grid.

If disabled, the load is supplied until the battery is empty.
"""
SMARTLOAD_SERIAL_NUMBER = RegisterName("smartload_serial_number")
"""Serial number of the SmartLoad (derived from the EMMA serial number)."""

# EMMA backup and time settings, from the "Backup power settings" and "Time setting" pages of the FusionSolar app.
EMMA_BACKUP_TIME_WARNING_THRESHOLD = RegisterName("emma_backup_time_warning_threshold")
"""Backup time below which the EMMA warns (min, 5-60)."""
EMMA_LAST_NTP_SYNC_TIME = RegisterName("emma_last_ntp_sync_time")
"""Time of the last successful NTP synchronisation of the EMMA (local wall-clock time, transformed to UTC)."""
EMMA_CLOCK_SOURCE = RegisterName("emma_clock_source")
"""Where the EMMA takes its time from (see EmmaClockSource)."""
