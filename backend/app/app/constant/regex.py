import re

SYMBOL_PATTERN = r"[ !\"#$%&'()*+,\-./:;<=>?@\[\\\]^_`{|}~]"

PASSWORD_PATTERN = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[!\"#$%&'()*+,-./:;<=>?@[\\\]^_`{|}~.])[A-Za-z0-9!\"#$%&'()*+,-./:;<=>?@[\\\]^_`{|}~.]{8,}$"
PASSWORD_PATTERN_FOR_LOGIN = r"[A-Za-z0-9!\"#$%&'()*+,-./:;<=>?@[\\\]^_`{|}~.]{8,}$"

# 先頭に記号を含まない任意の文字列または空文字列
POSITION_PATTERN = rf"^([^\{SYMBOL_PATTERN}.*)?$"
PHONE_NUMBER_PATTERN = r"^(\+\d{10,15})?$"    # 国際電話番号または空文字列
PHONE_NUMBER_PATTERN_REQUIRED = r"^\+\d{10,15}$"    # 国際電話番号
INTERNATIONAL_PHONE_NUMBER_REGEX = r"^(?:0\d{9,10}|\+?\d{10,15})$"

NOT_FREE_DOMAIN_EMAIL = "^([\w.-]+)@(\[(\d{1,3}\.){3}|(?!hotmail|gmail|googlemail|yahoo|gmx|ymail|outlook|bluewin|protonmail|t\-online|web\.|online\.|aol\.|live\.|docomo|ezweb|softbank|i\.softbank|icloud|ybb|zoho)(([a-zA-Z\d-]+\.)+))([a-zA-Z]{2,63}|\d{1,3})(\]?)$"

# Black List of competitors
# This is a list of domains that are blocked from registration
competitor_domains = [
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
]
competitor_domain_pattern = "|".join([re.escape(domain) for domain in competitor_domains])
COMPETITOR_LIST_DOMAIN_EMAIL = rf"^[\w\.-]+@(?:{competitor_domain_pattern})$"
