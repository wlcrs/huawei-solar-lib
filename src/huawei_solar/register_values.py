"""Definitions of register values returned by the Huawei inverter."""

from enum import IntEnum, IntFlag
from typing import NamedTuple


class GridCode(NamedTuple):
    """GridCode."""

    standard: str
    country: str


class Alarm(NamedTuple):
    """Alarm."""

    name: str
    id: int
    level: str


class OnOffBit(NamedTuple):
    """Bit with different meaning when on or off."""

    off_value: str
    on_value: str


DEVICE_STATUS_DEFINITIONS = {
    0x0000: "Standby: initializing",
    0x0001: "Standby: detecting insulation resistance",
    0x0002: "Standby: detecting irradiation",
    0x0003: "Standby: grid detecting",
    0x0100: "Starting",
    0x0200: "On-grid",
    0x0201: "Grid Connection: power limited",
    0x0202: "Grid Connection: self-derating",
    0x0203: "Off-grid mode: running",
    0x0300: "Shutdown: fault",
    0x0301: "Shutdown: command",
    0x0302: "Shutdown: OVGR",
    0x0303: "Shutdown: communication disconnected",
    0x0304: "Shutdown: power limited",
    0x0305: "Shutdown: manual startup required",
    0x0306: "Shutdown: DC switches disconnected",
    0x0307: "Shutdown: rapid cutoff",
    0x0308: "Shutdown: input underpowered",
    # cfr. https://github.com/wlcrs/huawei_solar/issues/1124
    0x030C: "Shutdown: ESS end-of-discharge",
    0x0401: "Grid scheduling: cosphi-P curve",
    0x0402: "Grid scheduling: Q-U curve",
    0x0403: "Grid scheduling: PF-U curve",
    0x0404: "Grid scheduling: dry contact",
    0x0405: "Grid scheduling: Q-P curve",
    0x0500: "Spot-check ready",
    0x0501: "Spot-checking",
    0x0600: "Inspecting",
    0x0700: "AFCI self check",
    0x0800: "I-V scanning",
    0x0900: "DC input detection",
    0x0A00: "Running: off-grid charging",
    0xA000: "Standby: no irradiation",
}


class _IntEnumWithPrettyString(IntEnum):
    def __str__(self) -> str:
        """Return pretty string representation."""
        return self.name.replace("_", " ").capitalize()


class StorageStatus(_IntEnumWithPrettyString):
    """Status of the attached energy storage."""

    OFFLINE = 0
    STANDBY = 1
    RUNNING = 2
    FAULT = 3
    SLEEP_MODE = 4


class StorageWorkingModesA(_IntEnumWithPrettyString):
    """Working mode of the Connected Energy Storage."""

    UNLIMITED = 0
    GRID_CONNECTION_WITH_ZERO_POWER = 1
    GRID_CONNECTION_WITH_LIMITED_POWER = 2


class StorageWorkingModesB(_IntEnumWithPrettyString):
    """Working mode of the Connected Energy Storage."""

    NONE = 0
    FORCIBLE_CHARGE_DISCHARGE = 1
    TIME_OF_USE_LG = 2
    FIXED_CHARGE_DISCHARGE = 3
    MAXIMISE_SELF_CONSUMPTION = 4
    FULLY_FED_TO_GRID = 5
    TIME_OF_USE_LUNA2000 = 6
    REMOTE_SCHEDULING_MAXIMUM_SELF_USE = 7
    REMOTE_SCHEDULING_FULL_INTERNET_ACCESS = 8
    REMOTE_SCHEDULING_TOU = 9
    AI_ENERGY_MANAGEMENT_AND_SCHEDULING = 10
    REMOTE_SCHEDULING_AI_CONTROL = 11
    THIRD_PARTY_DISPATCH = 12
    """Shown as "Third-party dispatch" by the FusionSolar app."""


class StorageWorkingModesC(_IntEnumWithPrettyString):
    """Working mode of the Connected Energy Storage."""

    ADAPTIVE = 0
    FIXED_CHARGE_DISCHARGE = 1
    MAXIMISE_SELF_CONSUMPTION = 2
    TIME_OF_USE_LG = 3
    FULLY_FED_TO_GRID = 4
    TIME_OF_USE_LUNA2000 = 5
    THIRD_PARTY_CONTROL = 6


class StorageProductModel(IntEnum):
    """Storage Product Model."""

    NONE = 0
    LG_RESU = 1
    HUAWEI_LUNA2000 = 2


class StorageForcibleChargeDischarge(_IntEnumWithPrettyString):
    """Storage Forcible charge/discharge mode."""

    STOP = 0
    CHARGE = 1
    DISCHARGE = 2


class StorageForcibleChargeDischargeTargetMode(_IntEnumWithPrettyString):
    """Storage Forcible charge/discharge target mode."""

    TIME = 0
    SOC = 1


class StorageExcessPvEnergyUseInTOU(_IntEnumWithPrettyString):
    """Storage Excess PV Energy use in Time-of-Use."""

    FED_TO_GRID = 0
    CHARGE = 1


class ActivePowerControlMode(_IntEnumWithPrettyString):
    """Inverter active power control mode (register 47415)."""

    UNLIMITED = 0  # default mode
    DI_ACTIVE_SCHEDULING = 1
    ZERO_POWER_GRID_CONNECTION = 5
    POWER_LIMITED_GRID_CONNECTION_WATT = 6
    POWER_LIMITED_GRID_CONNECTION_PERCENT = 7
    REMOTE_OUTPUT_CONTROL = 200
    """Shown as "Remote output control" by the FusionSolar app, which offers it when bit 11 of 30215 is set."""


class EmmaActivePowerControlMode(_IntEnumWithPrettyString):
    """Active power control mode returned by EMMA register 40100.

    Writes accept integer codes and the corresponding legacy ActivePowerControlMode members.
    """

    UNLIMITED = ActivePowerControlMode.UNLIMITED.value
    ZERO_POWER_GRID_CONNECTION = ActivePowerControlMode.ZERO_POWER_GRID_CONNECTION.value
    POWER_LIMITED_GRID_CONNECTION_WATT = ActivePowerControlMode.POWER_LIMITED_GRID_CONNECTION_WATT.value
    POWER_LIMITED_GRID_CONNECTION_PERCENT = ActivePowerControlMode.POWER_LIMITED_GRID_CONNECTION_PERCENT.value


class MeterStatus(_IntEnumWithPrettyString):
    """Power meter status."""

    OFFLINE = 0
    NORMAL = 1


class MeterType(_IntEnumWithPrettyString):
    """Power meter type."""

    SINGLE_PHASE = 0
    THREE_PHASE = 1


class MeterTypeCheck(_IntEnumWithPrettyString):
    """Power meter type check."""

    RECOGNIZING = 0
    MATCHES_WITH_METER = 1
    MATCHES_NOT_WITH_METER = 2


class BackupVoltageIndependentOperation(IntEnum):
    """Backup voltage independent operation."""

    BV_101V = 0
    BV_202V = 1


GRID_CODES = {
    0: GridCode("VDE-AR-N-4105", "Germany"),
    1: GridCode("NB/T 32004", "China"),
    2: GridCode("UTE C 15-712-1(A)", "France"),
    3: GridCode("UTE C 15-712-1(B)", "France"),
    4: GridCode("UTE C 15-712-1(C)", "France"),
    5: GridCode("VDE 0126-1-1-BU", "Bulgary"),
    6: GridCode("VDE 0126-1-1-GR(A)", "Greece"),
    7: GridCode("VDE 0126-1-1-GR(B)", "Greece"),
    8: GridCode("BDEW-MV", "Germany"),
    9: GridCode("G59-England", "UK"),
    10: GridCode("G59-Scotland", "UK"),
    11: GridCode("G83-England", "UK"),
    12: GridCode("G83-Scotland", "UK"),
    13: GridCode("CEI0-21", "Italy"),
    14: GridCode("EN50438-CZ", "Czech Republic"),
    15: GridCode("RD1699/661", "Spain"),
    16: GridCode("RD1699/661-MV480", "Spain"),
    17: GridCode("EN50438-NL", "Netherlands"),
    18: GridCode("C10/11", "Belgium"),
    19: GridCode("AS4777", "Australia"),
    20: GridCode("IEC61727", "General"),
    21: GridCode("Custom (50 Hz)", "Custom"),
    22: GridCode("Custom (60 Hz)", "Custom"),
    23: GridCode("CEI0-16", "Italy"),
    24: GridCode("CHINA-MV480", "China"),
    25: GridCode("CHINA-MV", "China"),
    26: GridCode("TAI-PEA", "Thailand"),
    27: GridCode("TAI-MEA", "Thailand"),
    28: GridCode("BDEW-MV480", "Germany"),
    29: GridCode("Custom MV480 (50 Hz)", "Custom"),
    30: GridCode("Custom MV480 (60 Hz)", "Custom"),
    31: GridCode("G59-England-MV480", "UK"),
    32: GridCode("IEC61727-MV480", "General"),
    33: GridCode("UTE C 15-712-1-MV480", "France"),
    34: GridCode("TAI-PEA-MV480", "Thailand"),
    35: GridCode("TAI-MEA-MV480", "Thailand"),
    36: GridCode("EN50438-DK-MV480", "Denmark"),
    37: GridCode("Japan standard (50 Hz)", "Japan"),
    38: GridCode("Japan standard (60 Hz)", "Japan"),
    39: GridCode("EN50438-TR-MV480", "Turkey"),
    40: GridCode("EN50438-TR", "Turkey"),
    41: GridCode("C11/C10-MV480", "Belgium"),
    42: GridCode("Philippines", "Philippines"),
    43: GridCode("Philippines-MV480", "Philippines"),
    44: GridCode("AS4777-MV480", "Australia"),
    45: GridCode("NRS-097-2-1", "South Africa"),
    46: GridCode("NRS-097-2-1-MV480", "South Africa"),
    47: GridCode("KOREA", "South Korea"),
    48: GridCode("IEEE 1547-MV480", "USA"),
    49: GridCode("IEC61727-60Hz", "General"),
    50: GridCode("IEC61727-60Hz-MV480", "General"),
    51: GridCode("CHINA_MV500", "China"),
    52: GridCode("ANRE", "Romania"),
    53: GridCode("ANRE-MV480", "Romania"),
    54: GridCode("ELECTRIC RULE NO.21-MV480", "California, USA"),
    55: GridCode("HECO-MV480", "Hawaii, USA"),
    56: GridCode("PRC_024_Eastern-MV480", "Eastern USA"),
    57: GridCode("PRC_024_Western-MV480", "Western USA"),
    58: GridCode("PRC_024_Quebec-MV480", "Quebec, Canada"),
    59: GridCode("PRC_024_ERCOT-MV480", "Texas, USA"),
    60: GridCode("PO12.3-MV480", "Spain"),
    61: GridCode("EN50438_IE-MV480", "Ireland"),
    62: GridCode("EN50438_IE", "Ireland"),
    63: GridCode("IEEE 1547a-MV480", "USA"),
    64: GridCode("Japan standard (MV420-50 Hz)", "Japan"),
    65: GridCode("Japan standard (MV420-60 Hz)", "Japan"),
    66: GridCode("Japan standard (MV440-50 Hz)", "Japan"),
    67: GridCode("Japan standard (MV440-60 Hz)", "Japan"),
    68: GridCode("IEC61727-50Hz-MV500", "General"),
    70: GridCode("CEI0-16-MV480", "Italy"),
    71: GridCode("PO12.3", "Spain"),
    72: GridCode("Japan standard (MV400-50 Hz)", "Japan"),
    73: GridCode("Japan standard (MV400-60 Hz)", "Japan"),
    74: GridCode("CEI0-21-MV480", "Italy"),
    75: GridCode("KOREA-MV480", "South Korea"),
    76: GridCode("Egypt ETEC", "Egypt"),
    77: GridCode("Egypt ETEC-MV480", "Egypt"),
    78: GridCode("CHINA_MV800", "China"),
    79: GridCode("IEEE 1547-MV600", "USA"),
    80: GridCode("ELECTRIC RULE NO.21-MV600", "California, USA"),
    81: GridCode("HECO-MV600", "Hawaii, USA"),
    82: GridCode("PRC_024_Eastern-MV600", "Eastern USA"),
    83: GridCode("PRC_024_Western-MV600", "Western USA"),
    84: GridCode("PRC_024_Quebec-MV600", "Quebec, Canada"),
    85: GridCode("PRC_024_ERCOT-MV600", "Texas, USA"),
    86: GridCode("IEEE 1547a-MV600", "USA"),
    87: GridCode("EN50549-LV", "Ireland"),
    88: GridCode("EN50549-MV480", "Ireland"),
    89: GridCode("Jordan-Transmission", "Jordan"),
    90: GridCode("Jordan-Transmission-MV480", "Jordan"),
    91: GridCode("NAMIBIA", "Namibia"),
    92: GridCode("ABNT NBR 16149", "Brazil"),
    93: GridCode("ABNT NBR 16149-MV480", "Brazil"),
    94: GridCode("SA_RPPs", "South Africa"),
    95: GridCode("SA_RPPs-MV480", "South Africa"),
    96: GridCode("INDIA", "India"),
    97: GridCode("INDIA-MV500", "India"),
    98: GridCode("ZAMBIA", "Zambia"),
    99: GridCode("ZAMBIA-MV480", "Zambia"),
    100: GridCode("Chile", "Chile"),
    101: GridCode("Chile-MV480", "Chile"),
    102: GridCode("CHINA-MV500-STD", "China"),
    103: GridCode("CHINA-MV480-STD", "China"),
    104: GridCode("Mexico-MV480", "Mexico"),
    105: GridCode("Malaysian", "Malaysia"),
    106: GridCode("Malaysian-MV480", "Malaysia"),
    107: GridCode("KENYA_ETHIOPIA", "East Africa"),
    108: GridCode("KENYA_ETHIOPIA-MV480", "East Africa"),
    109: GridCode("G59-England-MV800", "UK"),
    110: GridCode("NIGERIA", "Nigeria"),
    111: GridCode("NIGERIA-MV480", "Nigeria"),
    112: GridCode("DUBAI", "Dubai"),
    113: GridCode("DUBAI-MV480", "Dubai"),
    114: GridCode("Northern Ireland", "Northern Ireland"),
    115: GridCode("Northern Ireland-MV480", "Northern Ireland"),
    116: GridCode("Cameroon", "Cameroon"),
    117: GridCode("Cameroon-MV480", "Cameroon"),
    118: GridCode("Jordan Distribution", "Jordan"),
    119: GridCode("Jordan Distribution-MV480", "Jordan"),
    120: GridCode("Custom MV600-50Hz", "Custom"),
    121: GridCode("AS4777-MV800", "Australia"),
    122: GridCode("INDIA-MV800", "India"),
    123: GridCode("IEC61727-MV800", "General"),
    124: GridCode("BDEW-MV800", "Germany"),
    125: GridCode("ABNT NBR 16149-MV800", "Brazil"),
    126: GridCode("UTE C 15-712-1-MV800", "France"),
    127: GridCode("Chile-MV800", "Chile"),
    128: GridCode("Mexico-MV800", "Mexico"),
    129: GridCode("EN50438-TR-MV800", "Turkey"),
    130: GridCode("TAI-PEA-MV800", "Thailand"),
    131: GridCode("Philippines-MV800", "Philippines"),
    132: GridCode("Malaysian-MV800", "Malaysia"),
    133: GridCode("NRS-097-2-1-MV800", "South Africa"),
    134: GridCode("SA_RPPs-MV800", "South Africa"),
    135: GridCode("Jordan-Transmission-MV800", "Jordan"),
    136: GridCode("Jordan-Distribution-MV800", "Jordan"),
    137: GridCode("Egypt ETEC-MV800", "Egypt"),
    138: GridCode("DUBAI-MV800", "Dubai"),
    139: GridCode("SAUDI-MV800", "Saudi Arabia"),
    140: GridCode("EN50438_IE-MV800", "Ireland"),
    141: GridCode("EN50549-MV800", "Ireland"),
    142: GridCode("Northern Ireland-MV800", "Northern Ireland"),
    143: GridCode("CEI0-21-MV800", "Italy"),
    144: GridCode("IEC 61727-MV800-60Hz", "General"),
    145: GridCode("NAMIBIA_MV480", "Namibia"),
    146: GridCode("Japan (LV202-50Hz)", "Japan"),
    147: GridCode("Japan (LV202-60Hz)", "Japan"),
    148: GridCode("Pakistan-MV800", "Pakistan"),
    149: GridCode("BRASIL-ANEEL-MV800", "Brazil"),
    150: GridCode("Israel-MV800", "Israel"),
    151: GridCode("CEI0-16-MV800", "Italy"),
    152: GridCode("ZAMBIA-MV800", "Zambia"),
    153: GridCode("KENYA_ETHIOPIA-MV800", "East Africa"),
    154: GridCode("NAMIBIA_MV800", "Namibia"),
    155: GridCode("Cameroon-MV800", "Cameroon"),
    156: GridCode("NIGERIA-MV800", "Nigeria"),
    157: GridCode("ABUDHABI-MV800", "Abu Dhabi"),
    158: GridCode("LEBANON", "Lebanon"),
    159: GridCode("LEBANON-MV480", "Lebanon"),
    160: GridCode("LEBANON-MV800", "Lebanon"),
    161: GridCode("ARGENTINA-MV800", "Argentina"),
    162: GridCode("ARGENTINA-MV500", "Argentina"),
    163: GridCode("Jordan-Transmission-HV", "Jordan"),
    164: GridCode("Jordan-Transmission-HV480", "Jordan"),
    165: GridCode("Jordan-Transmission-HV800", "Jordan"),
    166: GridCode("TUNISIA", "Tunisia"),
    167: GridCode("TUNISIA-MV480", "Tunisia"),
    168: GridCode("TUNISIA-MV800", "Tunisia"),
    169: GridCode("JAMAICA-MV800", "Jamaica"),
    170: GridCode("AUSTRALIA-NER", "Australia"),
    171: GridCode("AUSTRALIA-NER-MV480", "Australia"),
    172: GridCode("AUSTRALIA-NER-MV800", "Australia"),
    173: GridCode("SAUDI", "Saudi Arabia"),
    174: GridCode("SAUDI-MV480", "Saudi Arabia"),
    175: GridCode("Ghana-MV480", "Ghana"),
    176: GridCode("Israel", "Israel"),
    177: GridCode("Israel-MV480", "Israel"),
    178: GridCode("Chile-PMGD", "Chile"),
    179: GridCode("Chile-PMGD-MV480", "Chile"),
    180: GridCode("VDE-AR-N4120-HV", "Germany"),
    181: GridCode("VDE-AR-N4120-HV480", "Germany"),
    182: GridCode("VDE-AR-N4120-HV800", "Germany"),
    183: GridCode("IEEE 1547-MV800", "USA"),
    184: GridCode("Nicaragua-MV800", "Nicaragua"),
    185: GridCode("IEEE 1547a-MV800", "USA"),
    186: GridCode("ELECTRIC RULE NO.21-MV800", "California, USA"),
    187: GridCode("HECO-MV800", "Hawaii, USA"),
    188: GridCode("PRC_024_Eastern-MV800", "Eastern USA"),
    189: GridCode("PRC_024_Western-MV800", "Western USA"),
    190: GridCode("PRC_024_Quebec-MV800", "Quebec, Canada"),
    191: GridCode("PRC_024_ERCOT-MV800", "Texas, USA"),
    192: GridCode("Custom-MV800-50Hz", "Custom"),
    193: GridCode("RD1699/661-MV800", "Spain"),
    194: GridCode("PO12.3-MV800", "Spain"),
    195: GridCode("Mexico-MV600", "Mexico"),
    196: GridCode("Vietnam-MV800", "Vietnam"),
    197: GridCode("CHINA-LV220/380", "China"),
    198: GridCode("SVG-LV", "Dedicated"),
    199: GridCode("Vietnam", "Vietnam"),
    200: GridCode("Vietnam-MV480", "Vietnam"),
    201: GridCode("Chile-PMGD-MV800", "Chile"),
    202: GridCode("Ghana-MV800", "Ghana"),
    203: GridCode("TAIPOWER", "Taiwan"),
    204: GridCode("TAIPOWER-MV480", "Taiwan"),
    205: GridCode("TAIPOWER-MV800", "Taiwan"),
    206: GridCode("IEEE 1547-LV208", "USA"),
    207: GridCode("IEEE 1547-LV240", "USA"),
    208: GridCode("IEEE 1547a-LV208", "USA"),
    209: GridCode("IEEE 1547a-LV240", "USA"),
    210: GridCode("ELECTRIC RULE NO.21-LV208", "USA"),
    211: GridCode("ELECTRIC RULE NO.21-LV240", "USA"),
    212: GridCode("HECO-O+M+H-LV208", "USA"),
    213: GridCode("HECO-O+M+H-LV240", "USA"),
    214: GridCode("PRC_024_Eastern-LV208", "USA"),
    215: GridCode("PRC_024_Eastern-LV240", "USA"),
    216: GridCode("PRC_024_Western-LV208", "USA"),
    217: GridCode("PRC_024_Western-LV240", "USA"),
    218: GridCode("PRC_024_ERCOT-LV208", "USA"),
    219: GridCode("PRC_024_ERCOT-LV240", "USA"),
    220: GridCode("PRC_024_Quebec-LV208", "USA"),
    221: GridCode("PRC_024_Quebec-LV240", "USA"),
    222: GridCode("ARGENTINA-MV480", "Argentina"),
    223: GridCode("Oman", "Oman"),
    224: GridCode("Oman-MV480", "Oman"),
    225: GridCode("Oman-MV800", "Oman"),
    226: GridCode("Kuwait", "Kuwait"),
    227: GridCode("Kuwait-MV480", "Kuwait"),
    228: GridCode("Kuwait-MV800", "Kuwait"),
    229: GridCode("Bangladesh", "Bangladesh"),
    230: GridCode("Bangladesh-MV480", "Bangladesh"),
    231: GridCode("Bangladesh-MV800", "Bangladesh"),
    232: GridCode("Chile-Net_Billing", "Chile"),
    233: GridCode("EN50438-NL-MV480", "Netherlands"),
    234: GridCode("Bahrain", "Bahrain"),
    235: GridCode("Bahrain-MV480", "Bahrain"),
    236: GridCode("Bahrain-MV800", "Bahrain"),
    237: GridCode("Fuel-Engine-Grid", "Dedicated"),
    238: GridCode("Japan-MV550-50Hz", "Japan"),
    239: GridCode("Japan-MV550-60Hz", "Japan"),
    241: GridCode("ARGENTINA", "Argentina"),
    242: GridCode("KAZAKHSTAN-MV800", "Kazakhstan"),
    243: GridCode("Mauritius", "Mauritius"),
    244: GridCode("Mauritius-MV480", "Mauritius"),
    245: GridCode("Mauritius-MV800", "Mauritius"),
    246: GridCode("Oman-PDO-MV800", "Oman"),
    247: GridCode("EN50438-SE", "Sweden"),
    248: GridCode("TAI-MEA-MV800", "Thailand"),
    249: GridCode("Pakistan", "Pakistan"),
    250: GridCode("Pakistan-MV480", "Pakistan"),
    251: GridCode("PORTUGAL-MV800", "Portugal"),
    252: GridCode("HECO-L+M-LV208", "USA"),
    253: GridCode("HECO-L+M-LV240", "USA"),
    254: GridCode("C10/11-MV800", "Belgium"),
    255: GridCode("Austria", "Austria"),
    256: GridCode("Austria-MV480", "Austria"),
    257: GridCode("G98", "UK"),
    258: GridCode("G99-TYPEA-LV", "UK"),
    259: GridCode("G99-TYPEB-LV", "UK"),
    260: GridCode("G99-TYPEB-HV", "UK"),
    261: GridCode("G99-TYPEB-HV-MV480", "UK"),
    262: GridCode("G99-TYPEB-HV-MV800", "UK"),
    263: GridCode("G99-TYPEC-HV-MV800", "UK"),
    264: GridCode("G99-TYPED-MV800", "UK"),
    265: GridCode("G99-TYPEA-HV", "UK"),
    266: GridCode("CEA-MV800", "India"),
    267: GridCode("EN50549-MV400", "Europe"),
    268: GridCode("VDE-AR-N4110", "Germany"),
    269: GridCode("VDE-AR-N4110-MV480", "Germany"),
    270: GridCode("VDE-AR-N4110-MV800", "Germany"),
    271: GridCode("Panama-MV800", "Panama"),
    272: GridCode("Macedonia-MV800", "Macedonia"),
    273: GridCode("NTS", "Spain"),
    274: GridCode("NTS-MV480", "Spain"),
    275: GridCode("NTS-MV800", "Spain"),
    276: GridCode("AS4777-WP", "Australia"),
    277: GridCode("CEA", "India"),
    278: GridCode("CEA-MV480", "India"),
    279: GridCode("SINGAPORE", "Singapore"),
    280: GridCode("SINGAPORE-MV480", "Singapore"),
    281: GridCode("SINGAPORE-MV800", "Singapore"),
    282: GridCode("HONGKONG", "Hong Kong"),
    283: GridCode("HONGKONG-MV480", "Hong Kong"),
    284: GridCode("C10/11-MV400", "Belgium"),
    285: GridCode("KOREA-MV800", "Korea"),
    286: GridCode("Cambodia", "Cambodia"),
    287: GridCode("Cambodia-MV480", "Cambodia"),
    288: GridCode("Cambodia-MV800", "Cambodia"),
    289: GridCode("EN50549-SE", "Sweden"),
    290: GridCode("GREG030", "Columbia"),
    291: GridCode("GREG030-MV440", "Columbia"),
    292: GridCode("GREG030-MV480", "Columbia"),
    293: GridCode("GREG030-MV800", "Columbia"),
    294: GridCode("PERU-MV800", "Peru"),
    295: GridCode("PORTUGAL", "Portugal"),
    296: GridCode("PORTUGAL-MV480", "Portugal"),
    297: GridCode("AS4777-ACT", "Australia"),
    298: GridCode("AS4777-NSW-ESS", "Australia"),
    299: GridCode("AS4777-NSW-AG", "Australia"),
    300: GridCode("AS4777-QLD", "Australia"),
    301: GridCode("AS4777-SA", "Australia"),
    302: GridCode("AS4777-VIC", "Australia"),
    303: GridCode("EN50549-PL", "Polamd"),
    304: GridCode("Island-Grid", "General"),
    305: GridCode("TAIPOWER-LV220", "China Taiwan"),
    306: GridCode("Mexico-LV220", "Mexico"),
    307: GridCode("ABNT NBR 161490LV127", "Brazil"),
    308: GridCode("Philippines-LV220-50Hz", "Philippines"),
    309: GridCode("Philippines-LV220-60Hz", "Philippines"),
    310: GridCode("Israel-HV800", "Israel"),
    311: GridCode("DENMARK-EN50549-DK1-LV230", "Denmark"),
    312: GridCode("DENMARK-EN50549-DK2-LV230", "Denmark"),
    313: GridCode("SWITZERLAND-NA/EEA:2020-LV230", "Switzerland"),
    314: GridCode("Japan-LV202-50Hz", "Japan"),
    315: GridCode("Japan-LC202-60Hz", "Japan"),
    316: GridCode("AUSTRIA-MV800", "Austria"),
    317: GridCode("AUSTRIA-HV800", "Austria"),
    318: GridCode("POLAND-EN50549-MV800", "Poland"),
    319: GridCode("IRELAND-EN50549-LV230", "Ireland"),
    320: GridCode("IRELAND-EN50549-MV480", "Ireland"),
    321: GridCode("IRELAND-EN50549-MV800", "Ireland"),
    322: GridCode("DENMARK-EN50549-MV800", "Denmark"),
    323: GridCode("FRANCE-RTE-MV800", "France"),
    324: GridCode("AUSTRALIA-AS4777_A-LV230", "Australia"),
    325: GridCode("AUSTRALIA-AS4777_B-LV230", "Australia"),
    326: GridCode("AUSTRALIA-AS4777_C-LV230", "Australia"),
    327: GridCode("AUSTRALIA-AS4777_NZ-LV230", "Australia"),
    328: GridCode("AUSTRALIA-AS4777_A-MV800", "Australia"),
    329: GridCode("CHINA-GBT34120-MV800", "China"),
    330: GridCode("UZBEKISTAN-MV800", "Uzbekistan"),
    331: GridCode("CHINA-GBT34120-MV380", "China"),
    333: GridCode("CHINA-MV690", "China"),
    334: GridCode("IEC61727-MV720", "India"),
    335: GridCode("INDIA-CEA-MV720", "India"),
    336: GridCode("SA-NRS-097-MV720", "South Africa"),
    337: GridCode("SA-RPPS-MV720", "South Africa"),
    338: GridCode("SAUDI-MV720", "Saudi Arabia"),
    339: GridCode("UZBEKISTAN-MV720", "Uzbekistan"),
    340: GridCode("EGYPT-ETEC-MC720", "Egypt"),
    341: GridCode("KAZAKHSTAN-MV690", "Kazakhstan"),
    342: GridCode("CHINA-CUSTOM-MV800", "China"),
    343: GridCode("JAPAN-MV200-50Hz", "Japan"),
    344: GridCode("JAPAN-MV210-50Hz", "Japan"),
    345: GridCode("JAPAN-MV230-50Hz", "Japan"),
    346: GridCode("JAPAN-MV250-50Hz", "Japan"),
    347: GridCode("JAPAN-MV200-60Hz", "Japan"),
    348: GridCode("JAPAN-MV210-60Hz", "Japan"),
    349: GridCode("JAPAN-MV230-60Hz", "Japan"),
    350: GridCode("JAPAN-MV250-60Hz", "Japan"),
    351: GridCode("CZECH-EN50549-LV230", "Czech Republic"),
    352: GridCode("CZECH-EN50549-MV480", "Czech Republic"),
    353: GridCode("CZECH-EN50549-MV800", "Czech Republic"),
    354: GridCode("CHINA_MV315", "China"),
    355: GridCode("KOREA-MV690-60Hz", "Korea"),
    356: GridCode("ANRE-MV800", "Romania"),
    357: GridCode("FINLAND-EN50549-LV230", "Finland"),
    358: GridCode("AUSTRIA-MV400-50Hz", "Austria"),
    359: GridCode("SAUDI-LV220", "Saudi Arabia"),
    360: GridCode("CHINA-MV285", "China"),
    361: GridCode("CHINA-MV360", "China"),
    362: GridCode("JAPAN-MV270-50Hz", "Japan"),
    363: GridCode("JAPAN-MV330-50Hz", "Japan"),
    364: GridCode("JAPAN-MV380-50Hz", "Japan"),
    365: GridCode("JAPAN-MV270-60Hz", "Japan"),
    366: GridCode("JAPAN-MV330-60Hz", "Japan"),
    367: GridCode("JAPAN-MV380-60Hz", "Japan"),
    368: GridCode("LITHUANIA-EN50549-MV800", "Lithuania"),
    369: GridCode("FINLAND-EN50549-MV400", "Finland"),
    370: GridCode("FINLAND-EN50549-MV480", "Finland"),
    371: GridCode("FINLAND-EN50549-MV800", "Finland"),
    372: GridCode("EN50549-SE-MV400", "Sweden"),
    373: GridCode("EN50549-SE-MV480", "Sweden"),
    374: GridCode("EN50549-SE-MV800", "Sweden"),
    375: GridCode("CEPM", "Dominican Republic"),
    376: GridCode("CEPM-MV480", "Dominican Republic"),
    377: GridCode("CEPM-MV800", "Dominican Republic"),
    378: GridCode("SA-BESF-L", "South Africa"),
    379: GridCode("SA-BESF-L-MV480", "South Africa"),
    380: GridCode("SA-BESF-L-MV800", "South Africa"),
    381: GridCode("SA-BESF-H", "South Africa"),
    382: GridCode("SA-BESF-H-MV480", "South Africa"),
    383: GridCode("SA-BESF-H-MV800", "South Africa"),
    384: GridCode("BRAZIL-P140-LV220", "Brzail"),
    385: GridCode("NEW CALEDONIA-LV230", "New Caledonia"),
    386: GridCode("Israel-MV400", "Israel"),
    387: GridCode("ANRE-TYPEB", "Romania"),
    388: GridCode("ANRE-TYPEB-MV480", "Romania"),
    389: GridCode("AUSTRIANER_TYPEB_LV400", "Austria"),
    390: GridCode("AUSTRIANER_TYPEB_LV480", "Austria"),
    391: GridCode("AUSTRIANER_TYPEB_MV400", "Austria"),
    392: GridCode("AUSTRIANER_TYPEB_MV480", "Austria"),
    393: GridCode("IRAQ-MV800", "Iraq"),
    394: GridCode("MOROCCO-MV800", "Morocco"),
    395: GridCode("ALGERIA-MV800", "Algeria"),
    396: GridCode("CHINA-GBT19964-MV800", "China"),
    397: GridCode("CHINA-GBT29319-MV800", "China"),
    398: GridCode("SENEGAL", "Senegal"),
    399: GridCode("SENEGAL-MV480", "Senegal"),
    400: GridCode("SENEGAL-MV800", "Senegal"),
    401: GridCode("NC2022", "New Caledonia"),
}

STATE_CODES_1 = {
    0b0000_0000_0000_0001: "Standby",
    0b0000_0000_0000_0010: "Grid-Connected",
    0b0000_0000_0000_0100: "Grid-Connected normally",
    0b0000_0000_0000_1000: "Grid connection with derating due to power rationing",
    0b0000_0000_0001_0000: "Grid connection with derating due to internal causes of the solar inverter",
    0b0000_0000_0010_0000: "Normal stop",
    0b0000_0000_0100_0000: "Stop due to faults",
    0b0000_0000_1000_0000: "Stop due to power rationing",
    0b0000_0001_0000_0000: "Shutdown",
    0b0000_0010_0000_0000: "Spot check",
}

STATE_CODES_2 = {
    0b0000_0000_0000_0001: OnOffBit("Locked", "Unlocked"),
    0b0000_0000_0000_0010: OnOffBit("PV disconnected", "PV connected"),
    0b0000_0000_0000_0100: OnOffBit("No DSP data collection", "DSP data collection"),
}

STATE_CODES_3 = {
    0b0000_0000_0000_0000_0000_0000_0000_0001: OnOffBit("On-grid", "Off-grid"),
    0b0000_0000_0000_0000_0000_0000_0000_0010: OnOffBit(
        "Off-grid switch disabled",
        "Off-grid switch enabled",
    ),
}

ALARM_CODES_1 = {
    0b0000_0000_0000_0001: Alarm("High String Input Voltage", 2001, "Major"),
    0b0000_0000_0000_0010: Alarm("DC Arc Fault", 2002, "Major"),
    0b0000_0000_0000_0100: Alarm("String Reverse Connection", 2011, "Major"),
    0b0000_0000_0000_1000: Alarm("String Current Backfeed", 2012, "Warning"),
    0b0000_0000_0001_0000: Alarm("Abnormal String Power", 2013, "Warning"),
    0b0000_0000_0010_0000: Alarm("AFCI Self-Check Fail", 2021, "Major"),
    0b0000_0000_0100_0000: Alarm("Phase Wire Short-Circuited to PE", 2031, "Major"),
    0b0000_0000_1000_0000: Alarm("Grid Loss", 2032, "Major"),
    0b0000_0001_0000_0000: Alarm("Grid Undervoltage", 2033, "Major"),
    0b0000_0010_0000_0000: Alarm("Grid Overvoltage", 2034, "Major"),
    0b0000_0100_0000_0000: Alarm("Grid Volt. Imbalance", 2035, "Major"),
    0b0000_1000_0000_0000: Alarm("Grid Overfrequency", 2036, "Major"),
    0b0001_0000_0000_0000: Alarm("Grid Underfrequency", 2037, "Major"),
    0b0010_0000_0000_0000: Alarm("Unstable Grid Frequency", 2038, "Major"),
    0b0100_0000_0000_0000: Alarm("Output Overcurrent", 2039, "Major"),
    0b1000_0000_0000_0000: Alarm("Output DC Component Overhigh", 2040, "Major"),
}

ALARM_CODES_2 = {
    0b0000_0000_0000_0001: Alarm("Abnormal Residual Current", 2051, "Major"),
    0b0000_0000_0000_0010: Alarm("Abnormal Grounding", 2061, "Major"),
    0b0000_0000_0000_0100: Alarm("Low Insulation Resistance", 2062, "Major"),
    0b0000_0000_0000_1000: Alarm("Overtemperature", 2063, "Minor"),
    0b0000_0000_0001_0000: Alarm("Device Fault", 2064, "Major"),
    0b0000_0000_0010_0000: Alarm("Upgrade Failed or Version Mismatch", 2065, "Minor"),
    0b0000_0000_0100_0000: Alarm("License Expired", 2066, "Warning"),
    0b0000_0000_1000_0000: Alarm("Faulty Monitoring Unit", 61440, "Minor"),
    0b0000_0001_0000_0000: Alarm("Faulty Power Collector", 2067, "Major"),
    0b0000_0010_0000_0000: Alarm("Battery abnormal", 2068, "Minor"),
    0b0000_0100_0000_0000: Alarm("Active Islanding", 2070, "Major"),
    0b0000_1000_0000_0000: Alarm("Passive Islanding", 2071, "Major"),
    0b0001_0000_0000_0000: Alarm("Transient AC Overvoltage", 2072, "Major"),
    0b0010_0000_0000_0000: Alarm("Peripheral port short circuit", 2075, "Warning"),
    0b0100_0000_0000_0000: Alarm("Churn output overload", 2077, "Major"),
    0b1000_0000_0000_0000: Alarm("Abnormal PV module configuration", 2080, "Major"),
}

ALARM_CODES_3 = {
    0b0000_0000_0000_0001: Alarm("Optimizer fault", 2081, "Warning"),
    0b0000_0000_0000_0010: Alarm("Built-in PID operation abnormal", 2085, "Minor"),
    0b0000_0000_0000_0100: Alarm("High input string voltage to ground", 2014, "Major"),
    0b0000_0000_0000_1000: Alarm("External Fan Abnormal", 2086, "Major"),
    0b0000_0000_0001_0000: Alarm("Battery Reverse Connection", 2069, "Major"),
    0b0000_0000_0010_0000: Alarm("On-grid/Off-grid controller abnormal", 2082, "Major"),
    0b0000_0000_0100_0000: Alarm("PV String Loss", 2015, "Warning"),
    0b0000_0000_1000_0000: Alarm("Internal Fan Abnormal", 2087, "Major"),
    0b0000_0001_0000_0000: Alarm("DC Protection Unit Abnormal", 2088, "Major"),
    0b0000_0010_0000_0000: Alarm("EL Unit Abnormal", 2089, "Minor"),
    0b0000_0100_0000_0000: Alarm(
        "Active Adjustment Instruction Abnormal",
        2090,
        "Major",
    ),
    0b0000_1000_0000_0000: Alarm(
        "Reactive Adjustment Instruction Abnormal",
        2091,
        "Major",
    ),
    0b0001_0000_0000_0000: Alarm("CT Wiring Abnormal", 2092, "Major"),
    0b0010_0000_0000_0000: Alarm(
        "DC Arc Fault(ADMC Alarm to be clear manually)",
        2003,
        "Major",
    ),
    0b0100_0000_0000_0000: Alarm("DC Switch Abnormal", 2093, "Minor"),
    0b1000_0000_0000_0000: Alarm(
        "Allowable discharge capacity of the battery is low",
        2094,
        "Warning",
    ),
}

# Consolidated master dictionary of Huawei alarm codes keyed directly by alarm_id
HUAWEI_ALARM_CODES: dict[int, Alarm] = {
    # Inverter PV & Arc Faults
    2001: Alarm("High String Input Voltage", 2001, "Major"),
    2002: Alarm("DC Arc Fault", 2002, "Major"),
    2003: Alarm("DC Arc Fault (ADMC Alarm to be clear manually)", 2003, "Major"),
    2011: Alarm("String Reverse Connection", 2011, "Major"),
    2012: Alarm("String Current Backfeed", 2012, "Warning"),
    2013: Alarm("Abnormal String Power", 2013, "Warning"),
    2014: Alarm("High input string voltage to ground", 2014, "Major"),
    2015: Alarm("PV String Loss", 2015, "Warning"),
    2021: Alarm("AFCI Self-Check Fail", 2021, "Major"),
    # Grid & AC Faults
    2031: Alarm("Phase Wire Short-Circuited to PE", 2031, "Major"),
    2032: Alarm("Grid Loss", 2032, "Major"),
    2033: Alarm("Grid Undervoltage", 2033, "Major"),
    2034: Alarm("Grid Overvoltage", 2034, "Major"),
    2035: Alarm("Grid Volt. Imbalance", 2035, "Major"),
    2036: Alarm("Grid Overfrequency", 2036, "Major"),
    2037: Alarm("Grid Underfrequency", 2037, "Major"),
    2038: Alarm("Unstable Grid Frequency", 2038, "Major"),
    2039: Alarm("Output Overcurrent", 2039, "Major"),
    2040: Alarm("Output DC Component Overhigh", 2040, "Major"),
    2051: Alarm("Abnormal Residual Current", 2051, "Major"),
    # Inverter Hardware & System Alarms
    2061: Alarm("Abnormal Grounding", 2061, "Major"),
    2062: Alarm("Low Insulation Resistance", 2062, "Major"),
    2063: Alarm("Overtemperature", 2063, "Minor"),
    2064: Alarm("Device Fault", 2064, "Major"),
    2065: Alarm("Upgrade Failed or Version Mismatch", 2065, "Minor"),
    2066: Alarm("License Expired", 2066, "Warning"),
    2067: Alarm("Faulty Power Collector", 2067, "Major"),
    2068: Alarm("Battery abnormal", 2068, "Minor"),
    2069: Alarm("Battery Reverse Connection", 2069, "Major"),
    2070: Alarm("Active Islanding", 2070, "Major"),
    2071: Alarm("Passive Islanding", 2071, "Major"),
    2072: Alarm("Transient AC Overvoltage", 2072, "Major"),
    2075: Alarm("Peripheral port short circuit", 2075, "Warning"),
    2077: Alarm("Churn output overload", 2077, "Major"),
    2080: Alarm("Abnormal PV module configuration", 2080, "Major"),
    2081: Alarm("Optimizer fault", 2081, "Warning"),
    2082: Alarm("On-grid/Off-grid controller abnormal", 2082, "Major"),
    2085: Alarm("Built-in PID operation abnormal", 2085, "Minor"),
    2086: Alarm("External Fan Abnormal", 2086, "Major"),
    2087: Alarm("Internal Fan Abnormal", 2087, "Major"),
    2088: Alarm("DC Protection Unit Abnormal", 2088, "Major"),
    2089: Alarm("EL Unit Abnormal", 2089, "Minor"),
    2090: Alarm("Active Adjustment Instruction Abnormal", 2090, "Major"),
    2091: Alarm("Reactive Adjustment Instruction Abnormal", 2091, "Major"),
    2092: Alarm("CT Wiring Abnormal", 2092, "Major"),
    2093: Alarm("DC Switch Abnormal", 2093, "Minor"),
    2094: Alarm("Allowable discharge capacity of the battery is low", 2094, "Warning"),
    # SmartLogger Alarms
    1100: Alarm("Abnormal Active Schedule", 1100, "Major"),
    1101: Alarm("Abnormal Reactive Schedule", 1101, "Major"),
    1103: Alarm("MCB Disconnect", 1103, "Major"),
    1104: Alarm("Abnormal Cubicle", 1104, "Major"),
    1105: Alarm("Device Address Conflict", 1105, "Major"),
    1106: Alarm("AC SPD Fault", 1106, "Major"),
    1107: Alarm("DI1 Custom Alarm", 1107, "Adaptable"),
    1108: Alarm("DI2 Custom Alarm", 1108, "Adaptable"),
    1109: Alarm("DI3 Custom Alarm", 1109, "Adaptable"),
    1110: Alarm("DI4 Custom Alarm", 1110, "Adaptable"),
    1111: Alarm("DI5 Custom Alarm", 1111, "Adaptable"),
    1112: Alarm("DI6 Custom Alarm", 1112, "Adaptable"),
    1113: Alarm("DI7 Custom Alarm", 1113, "Adaptable"),
    1114: Alarm("DI8 Custom Alarm", 1114, "Adaptable"),
    1115: Alarm("24V Power Failure", 1115, "Major"),
    1116: Alarm("WebUI Certificate Invalid", 1116, "Warning"),
    1117: Alarm("WebUI Certificate To Expire", 1117, "Warning"),
    1118: Alarm("WebUI Certificate Expired", 1118, "Major"),
    1119: Alarm("License Expired", 1119, "Warning"),
    1120: Alarm("Mgmt System Certificate Invalid", 1120, "Warning"),
    1121: Alarm("Mgmt System Certificate To Expire", 1121, "Warning"),
    1122: Alarm("Mgmt System Certificate Expired", 1122, "Major"),
    1129: Alarm("SmartLogger Certificate Invalid", 1129, "Warning"),
    1130: Alarm("SmartLogger Certificate About To Expire", 1130, "Warning"),
    1131: Alarm("SmartLogger Certificate Expired", 1131, "Major"),
    1132: Alarm("Smart Rack Controller Cables Not Connected", 1132, "Major"),
    1134: Alarm("Smart PCS Cables Not Connected", 1134, "Major"),
    1140: Alarm("Array Black Start Failed", 1140, "Minor"),
    1141: Alarm("ESS Shutdown", 1141, "Major"),
    1163: Alarm("PV Array Topology Abnormal", 1163, "Minor"),
    1164: Alarm("ESS Control Abnormal", 1164, "Minor"),
    1165: Alarm("Inconsistent PCS Parameters", 1165, "Major"),
    61440: Alarm("Faulty Monitoring Unit", 61440, "Minor"),
}


class StorageCapacityControlMode(IntEnum):
    """Storage Capacity Control Mode."""

    DISABLE = 0
    ACTIVE_CAPACITY_CONTROL = 1
    APPARENT_POWER_LIMIT = 2


class WlanWakeup(IntEnum):
    """WLAN Wakeup."""

    WAKEN_UP = 0
    DISABLED = 1


class RemoteChargeDischargeControlMode(IntEnum):
    """Remote Charge/Discharge Control Mode."""

    LOCAL_CONTROL = 0
    REMOTE_CONTROL_MAXIMUM_SELF_CONSUMPTION = 1
    REMOTE_CONTROL_FULLY_FED_TO_GRID = 2
    REMOTE_CONTROL_TOU = 3
    REMOTE_CONTROL_AI_CONTROL = 4


class EmmaExternalMeterRunningStatus(IntEnum):
    """Emma External Meter Running Status."""

    ONLINE = 0
    OFFLINE = 1


class EmmaEssControlMode(_IntEnumWithPrettyString):
    """Emma ESS Control Mode."""

    RESERVED_1 = 1
    MAXIMUM_SELF_CONSUMPTION = 2
    RESERVED_3 = 3
    FULLY_FED_TO_GRID = 4
    TIME_OF_USE = 5
    THIRD_PARTY_DISPATCH = 6


class EmmaLimitationMode(_IntEnumWithPrettyString):
    """Emma Limitation mode."""

    TOTAL_POWER = 0
    SINGLE_PHASE_POWER = 1


class EmmaPowerSupplyConfiguration(_IntEnumWithPrettyString):
    """EMMA Power Supply Configuration."""

    NONE = 0
    MAINS_ONLY = 1
    MAINS_AND_GENERATOR = 2
    GENERATOR_ONLY = 3


class EmmaConsiderMainsFaultyIf(IntEnum):
    """Consider mains to be faulty if."""

    OPEN = 0
    CLOSED = 1


class SDongleType(_IntEnumWithPrettyString):
    """SDongle Type."""

    NA = 1
    WLAN = 2
    _4G = 3
    WLAN_FE = 4


class SDongleDeviceSearchStatus(IntEnum):
    """SDongle Device Search Status."""

    SEARCH_COMPLETED = 0
    SEARCHING = 1
    SEARCH_FAILED = 2


class SDongleWirelessRouteAccessSignalStrength4G(_IntEnumWithPrettyString):
    """SDongle Wireless Route Access Signal Strength."""

    DISCONNECTED = 0x7FFF
    CONNECT_SUCCESS = 0x7FFC
    CONNECTING_OR_CONNECTION_FAILED = 0x7FFD
    DISCONNECTED_DUE_TO_AUTHENTICATION_FAILURE = 0x7FFE


class SDongleTrafficStatus4G(_IntEnumWithPrettyString):
    """SDongle Traffic Status."""

    NORMAL = 0
    WARNING = 1
    USED_UP = 2
    NO_PACKAGE_CONFIGURED = 0xFF


class SDonglePortMode(_IntEnumWithPrettyString):
    """SDongle Port Mode."""

    DUAL_PORT = 0
    SINGLE_PORT = 1


class SDongleNetworkMode4G(_IntEnumWithPrettyString):
    """SDongle Network Mode."""

    AUTO_SELECT_4G_3G_2G = 0
    AUTO_SELECT_3G_2G = 1
    ONLY_2G = 2


class SDongleConnectionPort(IntEnum):
    """SDongle Connection Port Mode."""

    PORT1 = 1
    PORT2 = 2


SMARTLOGGER_ALARM_CODES_1 = {
    0b0000_0000_0000_1000: Alarm("Abnormal Active Schedule", 1100, "Major"),
    0b0000_1000_0000_0000: Alarm("Abnormal Reactive Schedule", 1101, "Major"),
}

SMARTLOGGER_ALARM_CODES_2 = {
    0b0000_0000_0000_0010: Alarm("MCB Disconnect", 1103, "Major"),
    0b0000_0000_0000_0100: Alarm("Abnormal Cubicle", 1104, "Major"),
    0b0000_0000_0000_1000: Alarm("Device Address Conflict", 1105, "Major"),
    0b0000_0000_0001_0000: Alarm("AC SPD Fault", 1106, "Major"),
    0b0000_0000_0010_0000: Alarm("DI1 Custom Alarm", 1107, "Adaptable"),
    0b0000_0000_0100_0000: Alarm("DI2 Custom Alarm", 1108, "Adaptable"),
    0b0000_0000_1000_0000: Alarm("DI3 Custom Alarm", 1109, "Adaptable"),
    0b0000_0001_0000_0000: Alarm("DI4 Custom Alarm", 1110, "Adaptable"),
    0b0000_0010_0000_0000: Alarm("DI5 Custom Alarm", 1111, "Adaptable"),
    0b0000_0100_0000_0000: Alarm("DI6 Custom Alarm", 1112, "Adaptable"),
    0b0000_1000_0000_0000: Alarm("DI7 Custom Alarm", 1113, "Adaptable"),
    0b0001_0000_0000_0000: Alarm("DI8 Custom Alarm", 1114, "Adaptable"),
    0b0010_0000_0000_0000: Alarm("24V Power Failure", 1115, "Major"),
    0b0100_0000_0000_0000: Alarm("License Expired", 1119, "Warning"),
}

SMARTLOGGER_ALARM_CODES_3 = {
    0b0000_0000_0000_0001: Alarm("WebUI Certificate Invalid", 1116, "Warning"),
    0b0000_0000_0000_0010: Alarm("WebUI Certificate To Expire", 1117, "Warning"),
    0b0000_0000_0000_0100: Alarm("WebUI Certificate Expired", 1118, "Major"),
    0b0000_0000_0000_1000: Alarm("Mgmt System Certificate Invalid", 1120, "Warning"),
    0b0000_0000_0001_0000: Alarm("Mgmt System Certificate To Expire", 1121, "Warning"),
    0b0000_0000_0010_0000: Alarm("Mgmt System Certificate Expired", 1122, "Major"),
    0b0001_0000_0000_0000: Alarm("SmartLogger Certificate Invalid", 1129, "Warning"),
    0b0010_0000_0000_0000: Alarm("SmartLogger Certificate About To Expire", 1130, "Warning"),
    0b0100_0000_0000_0000: Alarm("SmartLogger Certificate Expired", 1131, "Major"),
    0b1000_0000_0000_0000: Alarm("Smart Rack Controller Cables Not Connected", 1132, "Major"),
}

SMARTLOGGER_ALARM_CODES_4 = {
    0b0000_0000_0000_0001: Alarm("Mgmt System 1 Certificate Invalid", 1120, "Warning"),
    0b0000_0000_0000_0010: Alarm("Mgmt System 1 Certificate To Expire", 1121, "Warning"),
    0b0000_0000_0000_0100: Alarm("Mgmt System 1 Certificate Expired", 1122, "Major"),
    0b0000_0000_0000_1000: Alarm("Smart PCS Cables Not Connected", 1134, "Major"),
}

SMARTLOGGER_ALARM_CODES_5 = {
    0b0000_0000_0000_0001: Alarm("Array Black Start Failed - Command Timing", 1140, "Minor"),
    0b0000_0000_0000_0010: Alarm("Array Black Start Failed - Condition Not Met", 1140, "Minor"),
    0b0000_0000_0000_0100: Alarm("Array Black Start Failed - No ESS", 1140, "Minor"),
    0b0000_0000_0000_1000: Alarm("Array Black Start Failed - ESS No Support", 1140, "Minor"),
    0b0000_0000_0001_0000: Alarm("Array Black Start Failed - PCS No Support", 1140, "Minor"),
    0b0000_0000_0010_0000: Alarm("Array Black Start Failed - ESS Failed", 1140, "Minor"),
    0b0000_0000_0100_0000: Alarm("Array Black Start Failed - No PCS", 1140, "Minor"),
    0b0000_0000_1000_0000: Alarm("Array Black Start Failed - PCS Failed", 1140, "Minor"),
    0b0000_0001_0000_0000: Alarm("ESS Shutdown upon STS Switch-off", 1141, "Major"),
    0b0010_0000_0000_0000: Alarm("ESS Shutdown - Battery EPO", 1141, "Minor"),
    0b0100_0000_0000_0000: Alarm("ESS Shutdown - Logger Disconnected from BMS", 1141, "Major"),
}

SMARTLOGGER_ALARM_CODES_6 = {
    0b0000_0000_0000_0001: Alarm("PV Array Topology Abnormal - Cable Check", 1163, "Minor"),
    0b0000_0000_0000_0010: Alarm("PV Array Topology Abnormal - DC Bus PCS Mismatch", 1163, "Major"),
    0b0000_0000_0000_0100: Alarm("ESS Control Abnormal", 1164, "Minor"),
    0b0000_0000_0000_1000: Alarm("Inconsistent PCS Parameters - VSG", 1165, "Major"),
    0b0000_0000_0001_0000: Alarm("Inconsistent PCS Parameters - GFM", 1165, "Major"),
}

SMARTLOGGER_ALARM_CODES_7 = {
    0b0000_0000_0000_0001: Alarm("PV Array Topology Abnormal - Cable Check", 1163, "Minor"),
    0b0000_0000_0000_0010: Alarm("PV Array Topology Abnormal - DC Bus PCS Mismatch", 1163, "Major"),
    0b0000_0000_0000_0100: Alarm("ESS Control Abnormal", 1164, "Minor"),
    0b0000_0000_0000_1000: Alarm("Inconsistent PCS Parameters - VSG", 1165, "Major"),
    0b0000_0000_0001_0000: Alarm("Inconsistent PCS Parameters - GFM", 1165, "Major"),
}


class SmartLoggerReactivePowerControl(IntEnum):
    """Reactive Power Control Mode."""

    NO_OUTPUT = 0
    REACTIVE_POWER_SCHEDULING_VIA_DI_PORT = 1
    REACTIVE_POWER_IN_ABSOLUTE_VALUE = 2
    POWER_FACTOR_FIXED_VALUE = 3
    Q_U_CHARACTERISTIC_CURVE = 4
    COS_PHI_CHARACTERISTICS_CURVE = 5
    Q_U_HYSTERESIS_CURVE = 6
    REMOTE_COMMUNICATION_SCHEDULING = 7
    POWER_FACTOR_CLOSED_LOOP_CONTROL_OLD = 9
    POWER_FACTOR_CLOSED_LOOP_CONTROL = 10
    PF_U_CHARACTERISTIC_CURVE = 12
    Q_P_CHARACTERISTIC_CURVE = 14
    SLAVE_SMARTLOGGER = 65533
    NO_SCHEDULING = 65534


class SmartLoggerWorkingMode(IntEnum):
    """Working Mode."""

    NO_CONTROL = 0
    RESERVED_1 = 1
    MAXIMUM_SELF_CONSUMPTION = 2
    RESERVED_3 = 3
    FULLY_FED_TO_GRID = 4
    TIME_OF_USE = 5
    CHARGE_DISCHARGE = 6
    TIME_OF_USE_FIXED_POWER = 7


class SmartLoggerShutDown(IntEnum):
    """Shutdown flags."""

    INVALID = 0
    SHUT_DOWN = 1


class SmartLoggerInOperation(IntEnum):
    """In operation flags."""

    INVALID = 0
    IN_OPERATION = 1


class DongleScenarioStatus(_IntEnumWithPrettyString):
    """Dongle networking and operating scenario status."""

    STANDALONE = 0
    """Standalone single-inverter scenario."""
    GRID_TIED = 1
    """Standard grid-tied SDongle scenario."""
    CASCADED = 2
    """Cascaded inverter network scenario."""
    MICROGRID = 3
    """Microgrid / hybrid third-party scenario."""


class StorageUnitConnectStatus(_IntEnumWithPrettyString):
    """Storage Unit connection status."""

    OFFLINE = 45056  # 0xB000
    """Storage unit is disconnected/offline."""
    ONLINE = 45057  # 0xB001
    """Storage unit is connected/online."""
    CONNECTED = 32764  # 0x7FFC
    """FE / bus connection established."""
    CONNECTING = 32765  # 0x7FFD
    """Connection in progress."""


class BatterySohCalibrationStatus(_IntEnumWithPrettyString):
    """Battery State of Health (SOH) calibration status."""

    IDLE = 0
    """Normal operation / calibration idle."""
    REQUIRED = 1
    """SOH calibration required / pending."""
    IN_PROGRESS = 2
    """SOH calibration actively in progress."""
    COMPLETED = 3
    """SOH calibration completed."""


class GridOutputMode(_IntEnumWithPrettyString):
    """Grid output connection mode."""

    THREE_PHASE_FOUR_WIRE = 0
    """Three-phase four-wire grid connection."""
    THREE_PHASE_THREE_WIRE = 1
    """Three-phase three-wire grid connection."""
    SINGLE_PHASE_TWO_WIRE = 2
    """Single-phase two-wire grid connection (L/N)."""
    SPLIT_PHASE_THREE_WIRE = 3
    """Split-phase three-wire grid connection (L1/L2/N)."""
    SPLIT_PHASE_TWO_WIRE = 4
    """Split-phase two-wire grid connection (L1/L2)."""


class InnerPidRunningMode(_IntEnumWithPrettyString):
    """Built-in PID running / operation mode."""

    DISABLED = 0
    """PID module operation disabled."""
    REPAIR = 1
    """Nighttime PID recovery/repair mode."""
    SUPPRESSION = 2
    """Daytime PID suppression mode."""
    SUPPRESSION_AND_REPAIR = 3
    """Continuous suppression and nighttime repair."""


class InnerPidCompensationDirection(_IntEnumWithPrettyString):
    """Built-in PID voltage offset compensation direction."""

    UNIDENTIFIED = 0
    """Compensation direction not identified."""
    PV_NEGATIVE_POSITIVE_OFFSET = 1
    """PV- positive offset voltage compensation."""
    PV_POSITIVE_NEGATIVE_OFFSET = 2
    """PV+ negative offset voltage compensation."""


class AfciMode(_IntEnumWithPrettyString):
    """AFCI (Arc Fault Circuit Interrupter) operational mode."""

    DISABLED = 0
    """AFCI disabled."""
    ENABLED = 1
    """AFCI standard protection enabled."""


class StorageHeatingStatus(_IntEnumWithPrettyString):
    """Energy storage battery heating film status."""

    OFF = 0
    """Battery heating is idle/off."""
    HEATING = 1
    """Battery heating is actively running."""


class Dongle4GNetworkMode(_IntEnumWithPrettyString):
    """SDongle 4G cellular network selection mode."""

    AUTO_4G_3G_2G = 0
    """Automatic 4G/3G/2G network selection."""
    AUTO_3G_2G = 1
    """Automatic 3G/2G network selection."""
    ONLY_2G = 2
    """Force 2G (GSM/GPRS) network connection only."""


class Dongle4GApnMode(_IntEnumWithPrettyString):
    """SDongle 4G APN configuration mode."""

    AUTOMATIC = 0
    """Automatic APN selection via SIM carrier profile."""
    MANUAL = 1
    """Manual APN parameter specification."""


class Dongle4GAuthenticationType(_IntEnumWithPrettyString):
    """SDongle 4G APN authentication protocol."""

    NONE = 0
    """No authentication required."""
    PAP = 1
    """Password Authentication Protocol (PAP)."""
    CHAP = 2
    """Challenge Handshake Authentication Protocol (CHAP)."""
    PAP_OR_CHAP = 3
    """Automatic negotiation of PAP or CHAP."""


class Dongle4GSignalStrength(_IntEnumWithPrettyString):
    """SDongle 4G cellular reception signal strength."""

    NO_SIGNAL = 0
    """No cellular signal detected."""
    VERY_WEAK = 1
    """Very weak reception (marginal connection)."""
    WEAK = 2
    """Weak reception."""
    MEDIUM = 3
    """Medium / good reception."""
    STRONG = 4
    """Strong reception."""
    VERY_STRONG = 5
    """Excellent signal reception."""


class Dongle4GModuleStatus(_IntEnumWithPrettyString):
    """SDongle 4G SIM card and modem status."""

    NO_SIM_CARD = 0
    """SIM card not detected in slot."""
    SIM_REGISTRATION_FAILED = 1
    """SIM card registration failed with cellular network."""
    NO_CONNECTION = 2
    """Modem active but no data connection established."""
    CONNECTED = 6
    """Cellular data connection actively established."""
    SIM_PRESENT = 100
    """SIM card present and recognized."""
    PIN_REQUIRED = 101
    """SIM PIN entry required to unlock card."""
    PUK_REQUIRED = 102
    """SIM PUK entry required (card locked)."""
    MODULE_NOT_INSERTED = 65535
    """4G wireless expansion module not inserted."""


class ActivePowerLimitationMode(_IntEnumWithPrettyString):
    """Grid active power export limitation mode."""

    TOTAL_POWER = 0
    """Active power limitation evaluated on total sum of all phases."""
    SINGLE_PHASE_POWER = 1
    """Active power limitation evaluated per individual phase."""


class ReactivePowerControlMode(_IntEnumWithPrettyString):
    """Grid reactive power control scheduling mode."""

    NO_OUTPUT = 0
    """No reactive power output."""
    REACTIVE_DISPATCH = 1
    """Direct reactive power dispatch."""
    CLOSED_LOOP_POWER_FACTOR = 10
    """Closed-loop power factor control."""


class MeterPowerDirection(_IntEnumWithPrettyString):
    """Power meter CT installation / power flow direction."""

    FORWARD = 0
    """Standard forward power direction (positive)."""
    REVERSE = 1
    """Reversed CT installation / power flow direction."""


class SmartLoggerEmiOperationMode(_IntEnumWithPrettyString):
    """SmartLogger environmental monitoring instrument (EMI) operating mode."""

    MASTER = 0
    """SmartLogger acts as Modbus master polling EMI sensors."""
    SLAVE = 1
    """SmartLogger acts as Modbus slave receiving sensor data."""


class SubdeviceSupportFlag(IntFlag):
    """Sub-device support feature flags (Register 30207).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    GRID_TIED_POINT_POWER_CONTROL = 1 << 2
    """Grid-tied point power control / DI scheduling support.

    Gates support for registers 40321-40324 (sub-device schedule power & control).
    """
    SUBDEVICE_MANAGEMENT = 1 << 3
    """Sub-device / cascade management support.

    Gates support for register 60450 (sub-device management).
    """
    BATTERY = 1 << 7
    """Energy storage system (ESS) / battery support.

    Gates support for registers 47075 (rn.STORAGE_MAXIMUM_CHARGING_POWER),
    47077 (rn.STORAGE_MAXIMUM_DISCHARGING_POWER), 47081 (rn.STORAGE_CHARGING_CUTOFF_CAPACITY),
    and 47082 (rn.STORAGE_DISCHARGING_CUTOFF_CAPACITY).
    """
    PERFORMANCE_DATA = 1 << 8
    """Performance data telemetry support.

    Gates support for register 14201 (performance data).
    """


class SubdeviceInPositionFlag(IntFlag):
    """Sub-device in-position detected flags (Register 30209).

    Indicates connected optional hardware. When 0, the device is not present and its registers should not be queried.
    """

    OPTIMIZERS = 1 << 2
    """PV optimizers present / connected.

    Gates support for register 47156 (unlock optimizer) and register 60460 (optimizer layout).
    """
    PHYSICAL_OPTIMIZER_LAYOUT_1 = 1 << 3
    """Physical optimizer layout support (flag 1).

    Gates support for register 60460 (optimizer layout).
    """
    PHYSICAL_OPTIMIZER_LAYOUT_2 = 1 << 5
    """Physical optimizer layout support (flag 2).

    Gates support for registers 47157 (optimizer power adjustment) and 60460 (optimizer layout).
    """
    BACKUP_BOX = 1 << 7
    """Backup Box / off-grid backup device present.

    Gates support for register 47102 (rn.STORAGE_BACKUP_POWER_STATE_OF_CHARGE).
    """
    ROUTER_WIFI_EXPANSION_1 = 1 << 9
    """Router Wi-Fi / WLAN expansion module present (flag 1).

    Gates support for registers 43048 (WLAN open condition) and 70049 (router Wi-Fi setting).
    """
    ROUTER_WIFI_EXPANSION_2 = 1 << 12
    """Router Wi-Fi / WLAN expansion module present (flag 2).

    Gates support for registers 43048 (WLAN open condition) and 70049 (router Wi-Fi setting).
    """


class FeatureMask1(IntFlag):
    """System and regional feature mask flags (Register 30211).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    LICENSE_MANAGEMENT = 1 << 19
    """License information management.

    Gates support for register 14200 (license info).
    """
    DAYLIGHT_SAVING_TIME = 1 << 30
    """Daylight Saving Time (DST) and timezone configuration.

    Gates support for registers 42900 (rn.DAYLIGHT_SAVING_TIME) and 43006 (rn.TIME_ZONE).
    """


class FeatureMask2(IntFlag):
    """Network, telemetry and battery limit feature mask flags (Register 30213).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    POWER_ADJUSTMENT_STATUS = 1 << 6
    """Active and reactive power regulation status reporting.

    Gates support for registers 35300 (active power regulation status)
    and 35304 (reactive power regulation status).
    """
    NTP_TIME_SYNCHRONIZATION = 1 << 14
    """NTP time synchronization support.

    Gates support for registers 35112 (last NTP sync status), 35113 (last NTP sync time),
    43311 (NTP sync toggle), 43312 (NTP server address), 43342 (NTP server port),
    and 43343 (NTP sync interval).
    """
    ROUTER_WIFI_SETTINGS = 1 << 15
    """Router / Wi-Fi configuration.

    Gates support for registers 43048 (WLAN open condition) and 70049 (router Wi-Fi setting).
    """
    ADVANCED_COMMUNICATION = 1 << 27
    """Advanced communication parameters.

    Gates support for register 43345.
    """
    BATTERY_CHARGE_DISCHARGE_LIMITS = 1 << 28
    """Battery charge/discharge power and capacity limits configuration.

    Gates support for registers 47075 (rn.STORAGE_MAXIMUM_CHARGING_POWER),
    47077 (rn.STORAGE_MAXIMUM_DISCHARGING_POWER), 47081 (rn.STORAGE_CHARGING_CUTOFF_CAPACITY),
    47082 (rn.STORAGE_DISCHARGING_CUTOFF_CAPACITY), 47242 (rn.STORAGE_POWER_OF_CHARGE_FROM_GRID),
    and 47249 (rn.STORAGE_FORCIBLE_DISCHARGE_POWER).
    """


class FeatureMask3(IntFlag):
    """Grid code and network protection feature mask flags (Register 30215).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    COMMUNICATION_FAIL_ACTIVE_POWER_DERATING = 1 << 6
    """Active power threshold when communication fails.

    Gates support for register 47424.
    """
    SECONDARY_GRID_TIED_CHARGE_POWER_LIMIT = 1 << 9
    """Secondary grid-tied charge power limit.

    Gates support for registers 47242 (rn.STORAGE_POWER_OF_CHARGE_FROM_GRID) and 47590.
    """
    GRID_CODE_PROTECTION_CURVES = 1 << 12
    """Grid code voltage/frequency protection curves (LVRT/HVRT).

    Gates support for registers 42001 (rn.GRID_OUTPUT_MODE), 42061 (rn.AUTO_STARTUP_UPON_GRID_RECOVERY),
    42084 (rn.GRID_CONNECTED_RECOVERY_MAX_VOLTAGE), 42200 (rn.LVRT_TRIGGER_THRESHOLD),
    and 42201-42204 (LVRT/HVRT reactive current compensation coefficients).
    """
    PV_STRING_ACCESS_DETECTION = 1 << 13
    """PV string access detection.

    Gates support for register 60200.
    """
    MODBUS_TCP_SETTINGS = 1 << 23
    """Modbus TCP server settings.

    Gates support for register 65666.
    """
    CAPACITY_CONTROL = 1 << 30
    """Energy storage capacity control / peak shaving support.

    Gates support for registers 47954 (rn.STORAGE_CAPACITY_CONTROL_MODE)
    and 47955 (rn.STORAGE_CAPACITY_CONTROL_SOC_PEAK_SHAVING).
    """


class FeatureMask4(IntFlag):
    """Protocol and scheduling feature mask flags (Register 30217).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    MANAGEMENT_SYSTEM_SETTINGS = 1 << 0
    """Management system protocol, server address and TLS settings.

    Gates support for registers 48021 (management system access), 48022 (management system server address),
    48052 (network status port), 48053 (SSL entry), 48054 (TLS version), and 48087 (protocol type).
    """
    BATTERY_WORKING_MODE_B = 1 << 9
    """Battery charge/discharge working mode B.

    Gates support for register 37006 (rn.STORAGE_UNIT_1_WORKING_MODE_B).
    """
    BAUD_RATE_NEGOTIATION_RS485_2_1 = 1 << 12
    """RS485-2 port baud rate auto-negotiation (flag 1).

    Gates support for registers 43024 (baud rate negotiation) and 43035 (baud rate setting).
    """
    LUNA_V200_SUPPORT = 1 << 15
    """LUNA V200 battery firmware compatibility.

    Indicates inverter firmware compatibility with LUNA2000 V200 battery packs.
    """
    DRY_CONTACT_SCHEDULING = 1 << 20
    """Dry contact scheduling settings.

    Gates support for registers 40300 (dry contact scheduling) and 42033 (rn.DRY_CONTACT_NORMAL_STATE).
    """
    BAUD_RATE_NEGOTIATION_RS485_2_2 = 1 << 22
    """RS485-2 port baud rate auto-negotiation (flag 2).

    Gates support for registers 43025 and 70068 (baud rate negotiation).
    """


class FeatureMask30342(IntFlag):
    """System and ESS feature mask flags (Register 30342).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    RAPID_SHUTDOWN = 1 << 1
    """Rapid shutdown on communication disconnect.

    Gates support for registers 47323 (rapid shutdown enabled) and 47324 (rapid shutdown wait time).
    """
    ESS_LOW_POWER = 1 << 4
    """Energy storage system (ESS) low power consumption mode.

    Gates support for register 47842 (rn.STORAGE_ESS_LOW_POWER).
    """
    NETWORKING_ENHANCEMENT = 1 << 6
    """Network signal enhancement.

    Gates support for register 47164.
    """
    COMMUNICATION_STATUS = 1 << 12
    """Communication status signal reporting.

    Gates support for register 35286.
    """


class FeatureMask30343(IntFlag):
    """Feature mask flags (register 30343), from the FusionSolar app. Only the bits used here are named."""

    TOU_DISCHARGE_TO_GRID_AND_LOAD = 1 << 5
    """Support for ChargeFlag.DISCHARGE_TO_GRID_AND_LOAD (2) in inverter TOU periods (47255)."""


class FeatureMask30283(IntFlag):
    """Third-party dispatch and grid-connection feature mask flags (Register 30283).

    When a bit is 0, the gated registers or options are unsupported by the inverter.
    """

    THIRD_PARTY_CONTROL = 1 << 8
    """Third-party control / dispatch working mode.

    Gates option 6 (THIRD_PARTY_CONTROL) on register 47086 (rn.STORAGE_WORKING_MODE_SETTINGS)
    and working mode 12 on register 37006 (rn.STORAGE_UNIT_1_WORKING_MODE_B).
    """
    CURRENT_LIMITING_GRID_CONNECTION = 1 << 12
    """Current-limiting grid connection control.

    Gates support for register 45230.
    """
    THREE_PHASE_UNBALANCE_CONTROL = 1 << 20
    """Three-phase unbalance control.

    Gates support for register 45238.
    """


class FeatureMask30306(IntFlag):
    """Battery maintenance and discharge adjustment feature mask flags (Register 30306).

    When a bit is 0, the gated registers or options are unsupported by the inverter.
    """

    BATTERY_RECHARGE = 1 << 9
    """Maintenance battery recharge mode.

    Together with a HUAWEI_LUNA2000 battery, gates support for registers 47780
    (rn.STORAGE_RECHARGE_SIGNAL) and 47783 (rn.STORAGE_RECHARGE_TARGET_SOC).
    """
    BATTERY_SAFETY_SELF_CHECK = 1 << 10
    """Battery safety self-check.

    Gates support for registers 37832, 37900, and 47782.
    """
    DISCHARGE_POWER_ADJUSTMENT = 1 << 15
    """Discharge power adjustment parameters.

    Together with FeatureMask2.BATTERY_CHARGE_DISCHARGE_LIMITS, gates support for registers
    47592 (rn.STORAGE_MAXIMUM_GRID_POWER_DURING_DISCHARGE) and 47593 (rn.STORAGE_ADJUSTMENT_DEADBAND).
    """


class FeatureMask30308(IntFlag):
    """Inverter operational capabilities and grid code feature mask flags (Register 30308).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    GRID_CODE = 1 << 0
    """Grid code configuration.

    Gates support for register 42000 (rn.GRID_CODE).
    """
    OUTPUT_MODE = 1 << 1
    """Grid output mode (three-phase three-wire vs three-phase four-wire).

    Gates support for register 42001 (rn.GRID_OUTPUT_MODE).
    """
    VOLTAGE_LEVEL = 1 << 2
    """Voltage rating level.

    Gates support for register 42002 (rn.ISLANDING_PROTECTION).
    """
    FREQUENCY_LEVEL = 1 << 3
    """Frequency rating level.

    Gates support for register 42003 (rn.INSULATION_RESISTANCE_PROTECTION_THRESHOLD).
    """
    REACTIVE_POWER_GRADIENT = 1 << 5
    """Reactive power change gradient.

    Gates support for register 42015.
    """
    ACTIVE_POWER_GRADIENT = 1 << 6
    """Active power change gradient.

    Gates support for register 42017.
    """
    SCHEDULE_INSTRUCTION_VALID_DURATION = 1 << 7
    """Schedule instruction valid duration.

    Gates support for register 42019.
    """
    MAX_APPARENT_POWER = 1 << 8
    """Maximum apparent power benchmark.

    Gates support for register 42021.
    """
    MAX_ACTIVE_POWER = 1 << 9
    """Maximum active power benchmark.

    Gates support for register 42023.
    """
    BACKUP_OFF_GRID_SWITCHING = 1 << 10
    """Off-grid / backup mode switching support.

    Gates support for registers 42044 (grid-tied/off-grid mode switching), 42045 (off-grid mode),
    45250 (parallel off-grid switchover), 47102 (rn.STORAGE_BACKUP_POWER_STATE_OF_CHARGE),
    47604 (rn.BACKUP_SWITCH_TO_OFF_GRID), and 47605 (rn.BACKUP_VOLTAGE_INDEPENDENT_OPERATION).
    42044 and 47604 also need FeatureMask30316.GRID_TIED_OFF_GRID_SWITCHING.
    """
    PQ_MODE = 1 << 11
    """PQ mode scheduling.

    Gates support for register 42046.
    """
    PID_COMPENSATION_DIRECTION = 1 << 12
    """Built-in PID compensation direction.

    Gates support for register 42048.
    """
    SPECIAL_CUT = 1 << 13
    """Special cut setting.

    Gates support for register 42050.
    """
    MPPT_MULTI_PEAK_SCANNING = 1 << 14
    """Multi-peak MPPT scanning.

    Gates support for register 42054 (rn.MPPT_MULTIMODAL_SCANNING).
    """
    MPPT_SCAN_INTERVAL = 1 << 15
    """MPPT scanning interval configuration.

    Gates support for register 42055 (rn.MPPT_SCANNING_INTERVAL).
    """


class FeatureMask30315(IntFlag):
    """Power derating and characteristic curves feature mask flags (Register 30315).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    DERATED_BY_FIXED_ACTIVE_POWER_W = 1 << 0
    """Derated by fixed active power in Watts.

    Gates support for register 40120.
    """
    POWER_FACTOR = 1 << 1
    """Power factor control.

    Gates support for register 40122 (rn.POWER_FACTOR_2).
    """
    REACTIVE_POWER_COMPENSATION_QS = 1 << 2
    """Reactive power compensation Q/S.

    Gates support for register 40123 (rn.REACTIVE_POWER_COMPENSATION).
    """
    ACTIVE_POWER_PERCENTAGE_DERATING = 1 << 3
    """Active power percentage derating.

    Gates support for register 40125 (rn.ACTIVE_POWER_PERCENTAGE_DERATING).
    """
    ACTIVE_POWER_FIXED_VALUE_DERATING = 1 << 4
    """Active power fixed value derating in kW.

    Gates support for register 40126 (rn.ACTIVE_POWER_FIXED_VALUE_DERATING).
    """
    NIGHTTIME_REACTIVE_POWER_COMPENSATION_QS = 1 << 5
    """Nighttime reactive power compensation Q-U.

    Gates support for register 40128 (rn.REACTIVE_POWER_COMPENSATION_AT_NIGHT).
    """
    COSPHI_P_CURVE = 1 << 6
    """cos phi - P characteristic curve.

    Gates support for register 40133.
    """
    PF_U_CURVE = 1 << 7
    """PF - U characteristic curve.

    Gates support for register 40175.
    """
    PF_VOLTAGE_DETECTION_FILTER_TIME = 1 << 8
    """PF-U voltage detection filter time.

    Gates support for register 42032.
    """
    REACTIVE_POWER_ADJUSTMENT_TIME = 1 << 9
    """Reactive power adjustment time.

    Gates support for registers 40124 (rn.REACTIVE_POWER_ADJUSTMENT_TIME)
    and 40196 (rn.CHARACTERISTIC_CURVE_REACTIVE_POWER_ADJUSTMENT_TIME).
    """
    OVERFREQUENCY_DERATING_RESPONSE_DURATION = 1 << 10
    """Overfrequency derating response duration.

    Gates support for register 42149.
    """
    QU_SCHEDULING = 1 << 12
    """Q-U scheduling trigger and exit thresholds.

    Gates support for registers 40038 (rn.Q_U_SCHEDULING_TRIGGER_POWER_PERCENTAGE)
    and 40198 (rn.Q_U_SCHEDULING_EXIT_POWER_PERCENTAGE).
    """
    QP_CURVE = 1 << 14
    """Q-P characteristic curve.

    Gates support for register 40354.
    """
    DRM = 1 << 15
    """Demand Response Enabling Device (DRM).

    Gates support for register 42013.
    """


class FeatureMask30316(IntFlag):
    """Off-grid switching feature mask flags (Register 30316).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    Only bit 1 is known, from the display conditions of the FusionSolar app.
    """

    GRID_TIED_OFF_GRID_SWITCHING = 1 << 1
    """Grid-tied / off-grid switching by the inverter.

    Together with FeatureMask30308.BACKUP_OFF_GRID_SWITCHING, gates support for registers 42044
    (grid-tied/off-grid mode switching) and 47604 (rn.BACKUP_SWITCH_TO_OFF_GRID).
    """


class FeatureMask30320(IntFlag):
    """Grid protection and off-grid independent operation feature mask flags (Register 30320).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    LVRT_ACTIVE_CURRENT_MAINTENANCE_COEFFICIENT = 1 << 0
    """LVRT active current maintenance coefficient.

    Gates support for register 42118.
    """
    CHARGE_VOLTAGE_DERATING = 1 << 2
    """Charge voltage derating.

    Gates support for register 42243.
    """
    PCH_U_CURVE = 1 << 3
    """Pch(U) power voltage characteristic curve.

    Gates support for register 65620.
    """
    GRID_RECONNECTION_DELAY_TIME = 1 << 4
    """Delay time for reconnecting automatically to power grid.

    Gates support for register 42092.
    """
    INITIAL_DELAY_FREQUENCY_SENSITIVE_MODE = 1 << 5
    """Initial delay in frequency-sensitive mode.

    Gates support for register 42053.
    """
    SHORTTIME_GRID_DISCONNECTION = 1 << 7
    """Short-time grid disconnection duration and quick startup.

    Gates support for registers 42105 and 42116.
    """
    V_PHASE_GROUNDED = 1 << 8
    """V-phase grounded detection.

    Gates support for register 42115 (rn.COMMUNICATION_RESUME_STARTUP).
    """
    VOLTAGE_IN_INDEPENDENT_OPERATION = 1 << 9
    """Voltage in independent operation (off-grid backup output voltage).

    Gates support for register 47605 (rn.BACKUP_VOLTAGE_INDEPENDENT_OPERATION).
    """
    CT_ANOMALY_DETECTION = 1 << 10
    """Current Transformer (CT) anomaly detection.

    Gates support for register 47320.
    """
    UNDERFREQUENCY_RISE_POWER_FREQUENCY = 1 << 12
    """Frequency of underfrequency rise power.

    Gates support for register 42185.
    """
    OVERFREQUENCY_DERATING_FREQUENCY = 1 << 13
    """Frequency of overfrequency derating.

    Gates support for register 42186.
    """


class FeatureMask30350(IntFlag):
    """Built-in PID and voltage rise suppression feature mask flags (Register 30350).

    When a bit is 0, the gated registers are unsupported by the inverter and should not be queried.
    """

    BUILTIN_PID_RUNNING_MODE = 1 << 0
    """Built-in PID module running mode.

    Gates support for register 42180.
    """
    NIGHTTIME_OFFGRID_PID_REPAIR = 1 << 2
    """Nighttime off-grid PID repair.

    Gates support for register 42183.
    """
    DAYTIME_VOLTAGE_RISE_SUPPRESSION_PU_CURVE = 1 << 3
    """Daytime voltage rise suppression P-U curve.

    Gates support for register 42184.
    """


class EmmaFeatureMask30122(IntFlag):
    """EMMA feature mask flags (Register 30122).

    When a bit is 1, the gated feature/registers are supported by the EMMA.
    """

    BAUD_RATE_NEGOTIATION = 1 << 1
    """Baud rate negotiation (Register 41210)."""
    BACKUP_SEAMLESS_SWITCH = 1 << 6
    """Seamless backup switching (Group 70054; registers 41213, 41215, 41216)."""
    GENERATOR_AND_MAINS_ANOMALY_DETECTION = 1 << 12
    """Generator parameters and mains anomaly detection (Registers 41215, 40345, 40347, 40348)."""
    MANAGEMENT_SYSTEM_AND_MODBUS_TCP = 1 << 14
    """Management system and Modbus TCP settings (Groups 70072, 70081)."""
    RESTORE_DEFAULTS = 1 << 16
    """Restore defaults option (Register 40512)."""
    OFF_GRID_BACKUP_TIME = 1 << 17
    """Estimated off-grid backup time (Register 30406)."""
    FEED_THRESHOLD_CROSSING_PROTECTION = 1 << 19
    """Feed threshold crossing protection (Group 70074; registers 40111-40114)."""
    THREE_PHASE_UNBALANCE_CONTROL = 1 << 20
    """Three-phase unbalance / split-phase power control (Group 70199; register 40110)."""
    CURRENT_LIMITING_GRID_CONNECTION = 1 << 26
    """Current-limiting grid connection (Group 70073; registers 40116-40119)."""
    NTP_CLOCK_SOURCE = 1 << 28
    """NTP clock source and server settings (Registers 40489, 40550, 40580-40582, 31008, 31010)."""
    ACTIVE_POWER_REMOTE_OUTPUT_CONTROL = 1 << 29
    """Active power remote output control (Group 70156; registers 41500-41552)."""
    MASTER_SLAVE_MODE = 1 << 30
    """Master/slave running mode (Register 40343)."""


class EmmaFeatureMask30124(IntFlag):
    """EMMA feature mask flags (Register 30124).

    When a bit is 1, the gated feature/registers are supported by the EMMA.
    """

    CT_ABNORMAL_WIRING_DETECTION = 1 << 0
    """CT abnormal wiring detection (Register 41008)."""
    DRM_CONTROL = 1 << 1
    """DRM switch and dry contact DRM function (Registers 40184, 40191)."""
    ECHONET = 1 << 3
    """ECHONET Lite configuration (Group 70204; register 40971)."""
    MANUAL_PARALLEL_OFF_GRID_SWITCHOVER = 1 << 9
    """Manual parallel/off-grid switchover (Register 40267)."""
    CHARGE_FROM_AC = 1 << 15
    """Charge from AC / grid charge controls (Registers 40051, 40052, and 40002 gating)."""
    POWER_GRID_SYSTEM = 1 << 18
    """Power grid system configuration (Register 41217)."""
    DEVICE_LOG = 1 << 22
    """Device log export (Group 70240)."""
    COM2_PORT_MODE = 1 << 24
    """COM2 port mode and communication status (Registers 40840, 40841, 32400)."""
    MANAGEMENT_SYSTEM_UNBINDING = 1 << 29
    """Management system unbinding (Group 70071)."""
    EXTERNAL_CT_AND_METER_APPLICATIONS = 1 << 30
    """External CT and power meter application settings (Registers 41006, 41012-41014)."""


class EmmaFeatureMask30126(IntFlag):
    """EMMA feature mask flags (Register 30126).

    When a bit is 1, the gated feature/registers are supported by the EMMA.
    """

    THIRD_PARTY_EMS_INTERCONNECTION = 1 << 0
    """Third-party EMS interconnection (Group 70318; register 31143)."""
    INNER_CT_APPLICATIONS = 1 << 9
    """Inner CT application settings (Register 41013)."""
    UPGRADE_DELAY = 1 << 17
    """Upgrade delay setting (Register 40613)."""
    DRY_CONTACT_LIMITATION_MODE = 1 << 19
    """Dry contact limitation mode (Registers 40191, 40101)."""


class EmmaFeatureMask30172(IntFlag):
    """EMMA feature mask flags (Register 30172).

    When a bit is 1, the gated feature/registers are supported by the EMMA.
    """

    STRING_VOLTAGE_LEVEL = 1 << 1
    """String voltage level (Register 41009)."""
    VOLTAGE_IN_INDEPENDENT_OPERATION = 1 << 2
    """Voltage in independent operation (Register 41010)."""
    OFF_GRID_BACKUP_POWER_SOC = 1 << 4
    """Off-grid backup power SOC (Register 40266)."""
    INSUFFICIENT_BACKUP_TIME_REMINDER = 1 << 5
    """Insufficient backup time reminder (Register 41216)."""
    BATTERY_EOD_EOC_SOC = 1 << 7
    """Battery end-of-discharge and end-of-charge SOC (Registers 40053, 40054)."""
    OFF_GRID_MODE = 1 << 11
    """Off-grid mode setting (Register 40268)."""


class EmmaFeatureMask30164(IntFlag):
    """EMMA feature hide/disable bitmask flags (Register 30164).

    Unlike standard FeatureMask registers, this register is an inverted
    (disable/hide) bitmask: when a bit is 1, the feature is disabled/hidden;
    when a bit is 0, the feature is allowed.
    """

    COM2_SERIAL_PARAMETERS = 1 << 2
    """COM2 serial communication parameters hidden/disabled.

    Gates support for registers 40836, 40837, and 40838.
    """
    POWER_LIMITED_GRID_CONNECTION = 1 << 3
    """Power-limited grid connection hidden/disabled.

    Gates support for group 70059 and register 40100 (rn.EMMA_POWER_CONTROL_MODE_AT_GRID_CONNECTION_POINT).
    """
    DI_SCHEDULING = 1 << 4
    """DI active power scheduling hidden/disabled.

    Gates support for group 70047 and register 40150.
    """
    CAPACITY_CONTROL = 1 << 5
    """Peak shaving / capacity control hidden/disabled.

    Gates support for group 70057 and registers 40200 (rn.EMMA_CAPACITY_CONTROL_MODE),
    40201 (rn.EMMA_CAPACITY_CONTROL_SOC_PEAK_SHAVING), and 40202 (rn.EMMA_CAPACITY_CONTROL_PERIODS).
    """


class ChargerChargingWaitReason(IntEnum):
    """Reason why charger is waiting / paused (Register 30516)."""

    UNKNOWN = 0
    WAITING_FOR_EV = 1
    HOUSEHOLD_POWER_EXCESSIVE = 2
    INSUFFICIENT_GREEN_POWER = 3
    PHASE_SWITCHING = 4


class ChargerMeterConnectStatus(IntEnum):
    """External power meter connection status (Register 30518)."""

    DISCONNECTED = 0
    CONNECTED = 1


class ChargerGunWorkStatus(IntEnum):
    """Charging gun / connector operational status (Register 31006)."""

    STANDBY = 0
    STANDBY_PLUGGED = 1
    SCHEDULED_WAITING = 2
    CHARGING = 3
    CHARGING_ENDED = 4
    FAULT = 5
    ORDERLY_WAITING = 6
    UPGRADING = 7
    CHARGING_STARTING = 8
    ALARM = 9
    GREEN_POWER_WAITING = 10
    GREEN_POWER_CHARGING = 11


class ChargerGunLockStatus(IntEnum):
    """Charging connector mechanical lock status (Register 31030)."""

    LOCKED = 0
    UNLOCKED = 1


class ChargerGunLockControlMode(IntEnum):
    """Connector lock control mode (Register 41006)."""

    ALWAYS_LOCKED = 0
    """Connector always locked"""
    LOCK_DURING_CHARGING = 1
    """Connector locked only while charging"""
    LOCK_WHEN_PLUGGED = 2
    """Connector locked when plugged in"""


class ChargerAcWiringMode(IntEnum):
    """AC grid wiring mode (Register 40036)."""

    SINGLE_PHASE = 0
    THREE_PHASE_FOUR_WIRE = 1


class ChargerContactorControlMode(IntEnum):
    """Contactor control mode (Register 40032)."""

    SINGLE_PHASE = 0
    THREE_PHASE = 1


class ChargerGunWorkMode(IntEnum):
    """Operating mode setting for the charging gun (Register 41000)."""

    FAST_CHARGING = 0
    GREEN_POWER_PRIORITY = 1


class ChargerChargingMethod(IntEnum):
    """Active charging method (Register 31040)."""

    IMMEDIATE_CHARGING = 0
    SCHEDULED_CHARGING = 1
    NEXT_TRIP_CHARGING = 2


class ChargerNetworkingMode(IntEnum):
    """Network connection interface mode (Register 40008)."""

    FAST_ETHERNET = 0
    WIFI = 1


class ChargerGroundingSystem(IntEnum):
    """Grounding system type (Register 40006)."""

    TN_TT = 0
    IT = 1


class ChargerIndicatorLightStatus(IntEnum):
    """Charger LED ring indicator light status / lamp language (Register 40038)."""

    STANDBY = 0
    """Idle / standby (pulsating white)"""
    AUTHENTICATION_WAITING = 1
    """Vehicle plugged in, waiting for authorization (steady blue)"""
    SCHEDULED_WAITING = 2
    """Scheduled charging waiting (pulsating blue)"""
    CHARGING = 3
    """Normal charging in progress (pulsating blue)"""
    CHARGING_COMPLETED = 4
    """Charging completed, connector plugged (steady blue)"""
    GREEN_POWER_CHARGING = 5
    """PV green power charging in progress (pulsating green)"""
    FAULT_ALARM = 6
    """System fault or alarm (steady or flashing red)"""
    UPGRADING = 7
    """Firmware upgrade in progress (flashing white)"""


class ChargerAcType(IntEnum):
    """Regional AC charger classification type (Register 30110)."""

    CBG = 0
    """China / CBG regional variant"""
    EUROPE = 1
    """European regional variant"""


class ChargerNetworkingResult(IntEnum):
    """Charger networking configuration outcome (Register 30114)."""

    SUCCESS = 0
    """Networking configuration successful"""
    FAILURE = 1
    """Networking configuration failed"""


class ChargerDispatchScenario(IntEnum):
    """Energy scheduling and dispatch scenario (Register 30132)."""

    PV_ESS_CHARGER_1_0_WITHOUT_METER = 0
    """PV + Energy Storage + Charger 1.0 without power meter"""
    PV_ESS_CHARGER_1_0_WITH_METER = 1
    """PV + Energy Storage + Charger 1.0 with power meter"""
    PV_ESS_CHARGER_2_0 = 2
    """PV + Energy Storage 2.0 scenario"""


class ChargerGunType(IntEnum):
    """Charging connector physical interface type (Register 31002)."""

    GB18487_TYPE_2 = 0
    """Standard GB18487 / Type 2 AC connector interface"""


class ChargerOutputRelayStatus(IntEnum):
    """Charging output main contactor / relay state (Register 31008)."""

    DISCONNECTED = 0
    """Contactor open / disconnected"""
    CONNECTED = 1
    """Contactor closed / connected"""


class ChargerReportedWorkMode(IntEnum):
    """Reported operating work mode of the charger gun (Register 31034)."""

    FAST_CHARGING = 0
    """Fast charging mode"""
    GREEN_POWER = 1
    """Green power / PV surplus priority mode"""
    NEXT_TRIP = 2
    """Next trip scheduled target mode"""


class ChargerDhcpStatus(IntEnum):
    """DHCP client state (Register 40010)."""

    ENABLED = 0
    """DHCP client enabled (automatic IPv4 configuration)"""
    DISABLED = 1
    """DHCP client disabled (static IPv4 configuration)"""


class ChargerFactoryReset(IntEnum):
    """Factory reset command (Register 40034)."""

    RESET = 0
    """Restore parameters to factory default settings"""


class ChargerVersionRollback(IntEnum):
    """Firmware version rollback permission (Register 40056)."""

    DISALLOWED = 0
    """Firmware version downgrade disallowed"""
    ALLOWED = 1
    """Firmware version downgrade allowed"""


class ChargerGunLockPresence(IntEnum):
    """Electronic connector lock hardware presence (Register 41012)."""

    PRESENT = 0
    """Motorized connector lock hardware present"""
    NOT_PRESENT = 1
    """Motorized connector lock hardware not present"""


class SmartGuardPhaseType(IntEnum):
    """SmartGuard phase type (register 30057)."""

    SINGLE_PHASE = 0
    THREE_PHASE = 1


class SmartGuardStatus(IntEnum):
    """SmartGuard running status (register 30509)."""

    STANDBY = 0
    ON_GRID = 1
    OFF_GRID_GENERATOR = 2
    OFF_GRID_INVERTER = 3
    OFF_GRID_GENERATOR_AND_INVERTER = 4
    BYPASSED = 5
    UNEXPECTED_SHUTDOWN = 6
    UNEXPECTED_SHUTDOWN_GRID_SUPPLY = 7


SMARTGUARD_OFF_GRID_STATUSES = frozenset(
    {
        SmartGuardStatus.OFF_GRID_GENERATOR,
        SmartGuardStatus.OFF_GRID_INVERTER,
        SmartGuardStatus.OFF_GRID_GENERATOR_AND_INVERTER,
    }
)


class SmartGuardGridSwitchover(IntEnum):
    """SmartGuard manual switchover command (register 40021)."""

    OFF_GRID = 0
    ON_GRID = 1


class BatteryPackHeatingStatus(_IntEnumWithPrettyString):
    """Battery pack heating status (registers 37929-37931)."""

    IDLE = 0
    """Pack heating is idle."""
    HEATING = 1
    """Pack heating is running."""
    FAULT = 2
    """Pack heating is faulty."""


class EmmaSystemState(_IntEnumWithPrettyString):
    """EMMA system grid state (register 31127)."""

    ON_GRID = 1
    """The system runs connected to the grid."""
    OFF_GRID = 2
    """The system runs off-grid (backup)."""
    STANDBY_OR_EXCEPTION = 3
    """Standby or an exception."""


class FeatureMask30341(IntFlag):
    """Feature mask flags (register 30341), from the FusionSolar app. Only the bits used here are named."""

    PARAMETER_LOCK = 1 << 12
    """The settings in ParameterLockFlags (register 30298) are held by the energy manager."""


class ParameterLockFlags(IntFlag):
    """Inverter settings held by the energy manager (register 30298), from the FusionSolar app.

    Only in force while FeatureMask30341.PARAMETER_LOCK is set. The register is written by the energy manager.
    """

    ACTIVE_POWER_PERCENTAGE_DERATING = 1 << 0
    """Derating by active power percentage (40125)."""
    ACTIVE_POWER_DERATING_KW = 1 << 1
    """Active power derating in kW (40120)."""
    ACTIVE_POWER_FIXED_VALUE_DERATING = 1 << 2
    """Active power derating by a fixed value in W (40126)."""
    REACTIVE_POWER_COMPENSATION = 1 << 3
    """Reactive power compensation Q/S (40123)."""
    POWER_FACTOR = 1 << 4
    """Power factor (40122)."""
    CHARGE_FROM_GRID = 1 << 5
    """Charge from grid (47087)."""
    GRID_CHARGE_MAXIMUM_POWER = 1 << 6
    """Maximum power for charging from the grid (47242)."""
    GRID_CHARGE_CUTOFF_SOC = 1 << 7
    """Grid charge cutoff SOC (47088)."""
    END_OF_CHARGE_SOC = 1 << 8
    """End-of-charge SOC (47081)."""
    END_OF_DISCHARGE_SOC = 1 << 9
    """End-of-discharge SOC (47082)."""


class SmartLoadControlMode(IntEnum):
    """SmartLoad control mode (register 40006)."""

    MANUAL = 0
    """The load was switched by hand, e.g. in the FusionSolar app."""
    AUTOMATIC = 1
    """The EMMA switches the load, e.g. by schedule or PV surplus."""


class SmartLoadSwitch(IntEnum):
    """SmartLoad switch command and state (register 40007)."""

    ON = 1
    OFF = 2


class SmartLoadOffGridMode(IntEnum):
    """SmartLoad supply mode while off-grid (register 40201)."""

    BASIC = 0
    """The load is not supplied while off-grid."""
    BATTERY = 1
    """The load is supplied by the battery between the stop and resume SOC."""


class ChargerFeatureMask4(IntFlag):
    """Charger feature mask 4 (register 40104), from the FusionSolar app. Only the bits used here are named."""

    RANDOM_DELAY_AND_UNDERVOLTAGE = 1 << 2
    """Random-delay charging (40200 / 40202) and the input undervoltage settings (40204 / 40206)."""


class FeatureMask30309(IntFlag):
    """Feature mask flags (register 30309), from the FusionSolar app. Only the bits used here are named."""

    AFCI = 1 << 7
    """Arc-fault detection enable (42073)."""


class FeatureMask30310(IntFlag):
    """Feature mask flags (register 30310), from the FusionSolar app. Only the bits used here are named."""

    INSULATION_RESISTANCE_THRESHOLD = 1 << 0
    """Insulation resistance protection threshold (42097)."""


class EmmaClockSource(_IntEnumWithPrettyString):
    """Where the EMMA takes its time from (register 40489)."""

    NTP = 0
    MANAGEMENT_SYSTEM = 1
