MAX_FILE_SIZE = 10 * 1024 * 1024
SEPARATOR = "|"
NO_CATEGORY = "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)"
IS_LABEL_EXIST = "ラベルあり"
IS_LABEL_NOT_EXIST = "なし"
NEED_CHECK = "確認してほしい"
NO_CATEGORY_DATA = "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)"
LIMIT = 100
LIMITED_LOGIN_WEEKS = 2
SPECIFIC_WITHIN_MINUTES = 10
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24
TFA_TOKEN_EXPIRE_MINUTES = 20
BULK_PDF_DOWNLOAD_MONTHLY_LIMIT = 10
MAX_BULK_PDF_DOWNLOAD_FILE_NUMBER = 3000

ERA_DICT = {
    "明治": 1868,
    "大正": 1912,
    "昭和": 1926,
    "平成": 1989,
    "令和": 2019,
}

EXCEL_RED = "EE857E"
EXCEL_BLUE = "DBE3F2"
EXCEL_GREEN = "E2F0D9"
EXCEL_YELLOW = "FFF2CC"
EXCEL_BRIGHT_YELLOW = "FFE474"
EXCEL_GRAY = "DADDE1"

COLUMN_SECTION2 = [
    "bomb",
    "fire",
    "fireCircle",
    "gas",
    "toxic",
    "corrosion",
    "exclamation",
    "health",
    "environment",
    "signalWords",
    "explosives",
    "flammableGases",
    "aerosols",
    "oxidizingGases",
    "gasesUnderPressure",
    "flammableLiquids",
    "flammableSolids",
    "selfReactive",
    "pyrophoricLiquids",
    "pyrophoricSolids",
    "selfHeating",
    "substancesAndMixtures",
    "oxidizingLiquids",
    "oxidizingSolids",
    "organicPeroxides",
    "corrosiveToMetals",
    "desensitizedExplosives",
    "acuteToxicityOral",
    "acuteToxicityDermal",
    "acuteToxicityInhalationGases",
    "acuteToxicityInhalationVapours",
    "acuteToxicityInhalationDusts",
    "acuteToxicityInhalationMists",
    "skinCorrosionIrritation",
    "seriousEyeDamageIrritation",
    "respiratorySensitization",
    "skinSensitization",
    "germCellMutagenicity",
    "carcinogenicity",
    "reproductiveToxicity",
    "reproductiveToxicity_hazard1",
    "reproductiveToxicity_hazard2",
    "reproductiveToxicity_hazard3",
    "reproductiveToxicity_hazard4",
    "reproductiveToxicity_hazard5",
    "reproductiveToxicity_hazard6",
    "reproductiveToxicity_hazard7",
    "reproductiveToxicity_hazard8",
    "reproductiveToxicity_hazard9",
    "reproductiveToxicity_hazard10",
    "specificTargetOrganToxicitySingleExposure",
    "specificTargetOrganToxicitySingleExposure_hazard1",
    "specificTargetOrganToxicitySingleExposure_hazard2",
    "specificTargetOrganToxicitySingleExposure_hazard3",
    "specificTargetOrganToxicitySingleExposure_hazard4",
    "specificTargetOrganToxicitySingleExposure_hazard5",
    "specificTargetOrganToxicitySingleExposure_hazard6",
    "specificTargetOrganToxicitySingleExposure_hazard7",
    "specificTargetOrganToxicitySingleExposure_hazard8",
    "specificTargetOrganToxicitySingleExposure_hazard9",
    "specificTargetOrganToxicitySingleExposure_hazard10",
    "specificTargetOrganToxicityRepeatedExposure",
    "specificTargetOrganToxicityRepeatedExposure_hazard1",
    "specificTargetOrganToxicityRepeatedExposure_hazard2",
    "specificTargetOrganToxicityRepeatedExposure_hazard3",
    "specificTargetOrganToxicityRepeatedExposure_hazard4",
    "specificTargetOrganToxicityRepeatedExposure_hazard5",
    "specificTargetOrganToxicityRepeatedExposure_hazard6",
    "specificTargetOrganToxicityRepeatedExposure_hazard7",
    "specificTargetOrganToxicityRepeatedExposure_hazard8",
    "specificTargetOrganToxicityRepeatedExposure_hazard9",
    "specificTargetOrganToxicityRepeatedExposure_hazard10",
    "aspirationHazard",
    "hazardousToTheAquaticEnvironmentAcute",
    "hazardousToTheAquaticEnvironmentLongTerm",
    "hazardousToTheOzoneLayer",
]

COLUMN_SECTION2_GHS = [
    "explosives",
    "flammableGases",
    "aerosols",
    "oxidizingGases",
    "gasesUnderPressure",
    "flammableLiquids",
    "flammableSolids",
    "selfReactive",
    "pyrophoricLiquids",
    "pyrophoricSolids",
    "selfHeating",
    "substancesAndMixtures",
    "oxidizingLiquids",
    "oxidizingSolids",
    "organicPeroxides",
    "corrosiveToMetals",
    "desensitizedExplosives",
    "acuteToxicityOral",
    "acuteToxicityDermal",
    "acuteToxicityInhalationGases",
    "acuteToxicityInhalationVapours",
    "acuteToxicityInhalationDusts",
    "acuteToxicityInhalationMists",
    "skinCorrosionIrritation",
    "seriousEyeDamageIrritation",
    "respiratorySensitization",
    "skinSensitization",
    "germCellMutagenicity",
    "carcinogenicity",
    "reproductiveToxicity",
    "reproductiveToxicity_hazard1",
    "reproductiveToxicity_hazard2",
    "reproductiveToxicity_hazard3",
    "reproductiveToxicity_hazard4",
    "reproductiveToxicity_hazard5",
    "reproductiveToxicity_hazard6",
    "reproductiveToxicity_hazard7",
    "reproductiveToxicity_hazard8",
    "reproductiveToxicity_hazard9",
    "reproductiveToxicity_hazard10",
    "specificTargetOrganToxicitySingleExposure",
    "specificTargetOrganToxicitySingleExposure_hazard1",
    "specificTargetOrganToxicitySingleExposure_hazard2",
    "specificTargetOrganToxicitySingleExposure_hazard3",
    "specificTargetOrganToxicitySingleExposure_hazard4",
    "specificTargetOrganToxicitySingleExposure_hazard5",
    "specificTargetOrganToxicitySingleExposure_hazard6",
    "specificTargetOrganToxicitySingleExposure_hazard7",
    "specificTargetOrganToxicitySingleExposure_hazard8",
    "specificTargetOrganToxicitySingleExposure_hazard9",
    "specificTargetOrganToxicitySingleExposure_hazard10",
    "specificTargetOrganToxicityRepeatedExposure",
    "specificTargetOrganToxicityRepeatedExposure_hazard1",
    "specificTargetOrganToxicityRepeatedExposure_hazard2",
    "specificTargetOrganToxicityRepeatedExposure_hazard3",
    "specificTargetOrganToxicityRepeatedExposure_hazard4",
    "specificTargetOrganToxicityRepeatedExposure_hazard5",
    "specificTargetOrganToxicityRepeatedExposure_hazard6",
    "specificTargetOrganToxicityRepeatedExposure_hazard7",
    "specificTargetOrganToxicityRepeatedExposure_hazard8",
    "specificTargetOrganToxicityRepeatedExposure_hazard9",
    "specificTargetOrganToxicityRepeatedExposure_hazard10",
    "aspirationHazard",
    "hazardousToTheAquaticEnvironmentAcute",
    "hazardousToTheAquaticEnvironmentLongTerm",
    "hazardousToTheOzoneLayer",
]

COLUMN_SECTION2_GHS_REPRODUCTIVE_TOXICITY = [
    "reproductiveToxicity",
    "reproductiveToxicity_hazard1",
    "reproductiveToxicity_hazard2",
    "reproductiveToxicity_hazard3",
    "reproductiveToxicity_hazard4",
    "reproductiveToxicity_hazard5",
    "reproductiveToxicity_hazard6",
    "reproductiveToxicity_hazard7",
    "reproductiveToxicity_hazard8",
    "reproductiveToxicity_hazard9",
    "reproductiveToxicity_hazard10",
]

COLUMN_SECTION2_GHS_SINGLE_EXPOSURE = [
    "specificTargetOrganToxicitySingleExposure",
    "specificTargetOrganToxicitySingleExposure_hazard1",
    "specificTargetOrganToxicitySingleExposure_hazard2",
    "specificTargetOrganToxicitySingleExposure_hazard3",
    "specificTargetOrganToxicitySingleExposure_hazard4",
    "specificTargetOrganToxicitySingleExposure_hazard5",
    "specificTargetOrganToxicitySingleExposure_hazard6",
    "specificTargetOrganToxicitySingleExposure_hazard7",
    "specificTargetOrganToxicitySingleExposure_hazard8",
    "specificTargetOrganToxicitySingleExposure_hazard9",
    "specificTargetOrganToxicitySingleExposure_hazard10",
]

COLUMN_SECTION2_GHS_REPEATED_EXPOSURE = [
    "specificTargetOrganToxicityRepeatedExposure",
    "specificTargetOrganToxicityRepeatedExposure_hazard1",
    "specificTargetOrganToxicityRepeatedExposure_hazard2",
    "specificTargetOrganToxicityRepeatedExposure_hazard3",
    "specificTargetOrganToxicityRepeatedExposure_hazard4",
    "specificTargetOrganToxicityRepeatedExposure_hazard5",
    "specificTargetOrganToxicityRepeatedExposure_hazard6",
    "specificTargetOrganToxicityRepeatedExposure_hazard7",
    "specificTargetOrganToxicityRepeatedExposure_hazard8",
    "specificTargetOrganToxicityRepeatedExposure_hazard9",
    "specificTargetOrganToxicityRepeatedExposure_hazard10",
]

COLUMN_SECTION2_LABEL = [
    "bomb",
    "fire",
    "fireCircle",
    "gas",
    "toxic",
    "corrosion",
    "exclamation",
    "health",
    "environment",
    "signalWords",
]

COLUMN_SECTION8 = [
    "id",
    "product_name",
    "chemical_name",
    "cas_number",
    "acgih_category",
    "acgih_ppm",
    "acgih_mg_m3",
    "acgih_other",
    "jsoh_category",
    "jsoh_dustclass",
    "jsoh_dusttype",
    "jsoh_ppm",
    "jsoh_mg_m3",
    "jsoh_other",
    "dnel_concerned",
    "dnel_term",
    "dnel_path",
    "dnel_method",
    "dnel_ppm",
    "dnel_1_mg_m3",
    "dnel_1_other",
    "skin_protection",
]

COLUMN_SECTION8_ACGIH = [
    "id",
    "product_name",
    "chemical_name",
    "cas_number_1",
    "cas_number_2",
    "cas_number_3",
    "cas_number_4",
    "cas_number_5",
    "cas_number_6",
    "cas_number_7",
    "cas_number_8",
    "cas_number_9",
    "cas_number_10",
    "acgih_category",
    "acgih_ppm",
    "acgih_mg_m3",
    "acgih_other",
]

COLUMN_SECTION8_JSOH = [
    "id",
    "product_name",
    "chemical_name",
    "cas_number_1",
    "cas_number_2",
    "cas_number_3",
    "cas_number_4",
    "cas_number_5",
    "cas_number_6",
    "cas_number_7",
    "cas_number_8",
    "cas_number_9",
    "cas_number_10",
    "jsoh_category",
    "jsoh_dustclass",
    "jsoh_dusttype",
    "jsoh_ppm",
    "jsoh_mg_m3",
    "jsoh_other",
]

COLUMN_SECTION8_DNEL_DMEL = [
    "id",
    "product_name",
    "chemical_name",
    "cas_number_1",
    "cas_number_2",
    "cas_number_3",
    "cas_number_4",
    "cas_number_5",
    "cas_number_6",
    "cas_number_7",
    "cas_number_8",
    "cas_number_9",
    "cas_number_10",
    "dnel_concerned",
    "dnel_term",
    "dnel_path",
    "dnel_method",
    "dnel_ppm",
    "dnel_1_mg_m3",
    "dnel_1_other",
]

COLUMN_SECTION8_SKIN_PROTECTION = [
    "skin_protection",
]

AVAILABLE_LOCALES = ['ja-JP', 'en-US']

DEFAULT_LOCALE = "ja-JP"

# Black List of competitors
# This is a list of domains that are blocked from registration
COMPETITOR_DOMAIN_LIST = {
    "nagase.co.jp",
    "i-emori.co.jp",
    "jcdb.co.jp",
    "sotas.co.jp",
    "dynagon.jp",
    "technohill.co.jp",
    "smartsds.jp",
    "ttsystems.com",
    "cbc.co.jp",
    "hearts-soul.co.jp",
    "iboughs.com",
    "andbot.co.jp",
}

# Support URLs
SUPPORT_LOGIN_ERROR_URL = "https://support.chemican.com/hc/ja/articles/10985213389839-%E3%83%AD%E3%82%B0%E3%82%A4%E3%83%B3%E6%99%82%E3%82%A8%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%83%E3%82%BB%E3%83%BC%E3%82%B8%E4%B8%80%E8%A6%A7-%E5%AF%BE%E5%87%A6%E6%B3%95"
ACTIVATION_LINK_SUPPORT_URL = "https://support.chemican.com/hc/ja/articles/10938677423247-%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%92%E7%AE%A1%E7%90%86%E3%81%99%E3%82%8B#:~:text=%E7%99%BB%E9%8C%B2%E6%9C%AA%E5%AE%8C%E4%BA%86%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%B8%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E7%99%BB%E9%8C%B2%E5%AE%8C%E4%BA%86%E3%83%A1%E3%83%BC%E3%83%AB%E3%82%92%E9%80%81%E4%BF%A1%E3%81%99%E3%82%8B"
