import re
from app.constant.regex import NOT_FREE_DOMAIN_EMAIL, PHONE_NUMBER_PATTERN, POSITION_PATTERN, SYMBOL_PATTERN

pattern_uuid = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
pattern_customer_id = r"cus_[0-9a-zA-Z]{13}"

def test_symbol_pattern():
    assert re.search(SYMBOL_PATTERN, " ") is not None
    assert re.search(SYMBOL_PATTERN, "!") is not None
    assert re.search(SYMBOL_PATTERN, "\"") is not None
    assert re.search(SYMBOL_PATTERN, "#") is not None
    assert re.search(SYMBOL_PATTERN, "$") is not None
    assert re.search(SYMBOL_PATTERN, "%") is not None
    assert re.search(SYMBOL_PATTERN, "&") is not None
    assert re.search(SYMBOL_PATTERN, "'") is not None
    assert re.search(SYMBOL_PATTERN, "(") is not None
    assert re.search(SYMBOL_PATTERN, ")") is not None
    assert re.search(SYMBOL_PATTERN, "*") is not None
    assert re.search(SYMBOL_PATTERN, "+") is not None
    assert re.search(SYMBOL_PATTERN, ",") is not None
    assert re.search(SYMBOL_PATTERN, "-") is not None
    assert re.search(SYMBOL_PATTERN, ".") is not None
    assert re.search(SYMBOL_PATTERN, "/") is not None
    assert re.search(SYMBOL_PATTERN, ":") is not None
    assert re.search(SYMBOL_PATTERN, ";") is not None
    assert re.search(SYMBOL_PATTERN, "<") is not None
    assert re.search(SYMBOL_PATTERN, "=") is not None
    assert re.search(SYMBOL_PATTERN, ">") is not None
    assert re.search(SYMBOL_PATTERN, "?") is not None
    assert re.search(SYMBOL_PATTERN, "@") is not None
    assert re.search(SYMBOL_PATTERN, "[") is not None
    assert re.search(SYMBOL_PATTERN, "\\") is not None
    assert re.search(SYMBOL_PATTERN, "]") is not None
    assert re.search(SYMBOL_PATTERN, "^") is not None
    assert re.search(SYMBOL_PATTERN, "_") is not None
    assert re.search(SYMBOL_PATTERN, "`") is not None
    assert re.search(SYMBOL_PATTERN, "{") is not None
    assert re.search(SYMBOL_PATTERN, "|") is not None
    assert re.search(SYMBOL_PATTERN, "}") is not None
    assert re.search(SYMBOL_PATTERN, "~") is not None
    assert re.search(SYMBOL_PATTERN, "a") is None
    assert re.search(SYMBOL_PATTERN, "A") is None
    assert re.search(SYMBOL_PATTERN, "1") is None
    assert re.search(SYMBOL_PATTERN, "あ") is None
    assert re.search(SYMBOL_PATTERN, "ア") is None
    assert re.search(SYMBOL_PATTERN, "ｱ") is None
    assert re.search(SYMBOL_PATTERN, "一") is None
    assert re.search(SYMBOL_PATTERN, "　") is None
    assert re.search(SYMBOL_PATTERN, "①") is None
    assert re.search(SYMBOL_PATTERN, "1️⃣") is None


def test_position_pattern():
    assert re.search(POSITION_PATTERN, "") is not None
    assert re.search(POSITION_PATTERN, "12345") is not None
    assert re.search(POSITION_PATTERN, "abcde") is not None
    assert re.search(POSITION_PATTERN, "ABCDE") is not None
    assert re.search(POSITION_PATTERN, "あいうえお") is not None
    assert re.search(POSITION_PATTERN, "アイウエオ") is not None
    assert re.search(POSITION_PATTERN, "ｱｲｳｴｵ") is not None
    assert re.search(POSITION_PATTERN, "一二三四五") is not None
    assert re.search(POSITION_PATTERN, "a!") is not None
    assert re.search(POSITION_PATTERN, "!a") is None
    assert re.search(POSITION_PATTERN, "@a") is None
    assert re.search(POSITION_PATTERN, "#a") is None
    assert re.search(POSITION_PATTERN, "$a") is None
    assert re.search(POSITION_PATTERN, "%a") is None
    assert re.search(POSITION_PATTERN, "^a") is None
    assert re.search(POSITION_PATTERN, "&a") is None
    assert re.search(POSITION_PATTERN, "*a") is None
    assert re.search(POSITION_PATTERN, "(a") is None
    assert re.search(POSITION_PATTERN, ")a") is None
    assert re.search(POSITION_PATTERN, "-a") is None
    assert re.search(POSITION_PATTERN, "_a") is None
    assert re.search(POSITION_PATTERN, "+a") is None
    assert re.search(POSITION_PATTERN, "=a") is None
    assert re.search(POSITION_PATTERN, "[a") is None
    assert re.search(POSITION_PATTERN, "{a") is None
    assert re.search(POSITION_PATTERN, "]a") is None
    assert re.search(POSITION_PATTERN, "}a") is None
    assert re.search(POSITION_PATTERN, ";a") is None
    assert re.search(POSITION_PATTERN, ":a") is None
    assert re.search(POSITION_PATTERN, "'a") is None
    assert re.search(POSITION_PATTERN, "\"a") is None
    assert re.search(POSITION_PATTERN, ",a") is None
    assert re.search(POSITION_PATTERN, "<a") is None
    assert re.search(POSITION_PATTERN, ".a") is None
    assert re.search(POSITION_PATTERN, ">a") is None
    assert re.search(POSITION_PATTERN, "/a") is None
    assert re.search(POSITION_PATTERN, "?a") is None
    assert re.search(POSITION_PATTERN, "\\a") is None
    assert re.search(POSITION_PATTERN, "|a") is None
    assert re.search(POSITION_PATTERN, "~a") is None
    assert re.search(POSITION_PATTERN, "`a") is None


def test_phone_pattern():
    assert re.search(PHONE_NUMBER_PATTERN, "+810123456") is None  # 9桁
    assert re.search(PHONE_NUMBER_PATTERN, "+8101234567") is not None  # 10桁
    assert re.search(PHONE_NUMBER_PATTERN, "+810123456789012") is not None  # 15桁
    assert re.search(PHONE_NUMBER_PATTERN, "+8101234567890123") is None  # 16桁
    assert re.search(PHONE_NUMBER_PATTERN, "810123456789") is None
    assert re.search(PHONE_NUMBER_PATTERN, "+9") is None
    assert re.search(PHONE_NUMBER_PATTERN, "+") is None
    assert re.search(PHONE_NUMBER_PATTERN, "") is not None
    assert re.search(PHONE_NUMBER_PATTERN, "090-1234-5678") is None
    assert re.search(PHONE_NUMBER_PATTERN, "03-1234-5678") is None


def test_not_free_domain_email():
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@example") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@example.") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@example.com") is not None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@gmail.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@yahoo.co.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@yahoo.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@outlook.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@icloud.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@ybb.ne.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@zoho.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@aol.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@docomo.ne.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@i.softbank.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@softbank.ne.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@ezweb.ne.jp") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@hotmail.com") is None
    assert re.search(NOT_FREE_DOMAIN_EMAIL, "example@hotmail.co.jp") is None
