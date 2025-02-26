import random
import string
from datetime import datetime, timedelta, timezone
from typing import Any, Optional, Union

import bcrypt
from app.core.config import settings
from jose import jwt

ALGORITHM = "HS256"


def generate_jwt_token(
    uuid: str,
    delta: timedelta = timedelta(minutes=settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES),
    token_type: str = "access_token",  # or "refresh_token"
    issuer: str = settings.ORIGIN_URL,
    company_id: Optional[str] = None,
) -> str:
    now = datetime.now(timezone.utc)
    expires = now + delta
    exp = int(expires.timestamp())
    encoded_jwt = jwt.encode(
        {
            "iss": issuer,
            "exp": exp,
            "nbf": now,
            "sub": uuid,
            "iat": now,
            "typ": token_type,
            "cid": company_id,
        },
        settings.SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return encoded_jwt


def verify_jwt_token(token: str) -> Optional[dict]:
    try:
        decoded_token = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])

        return decoded_token
    except jwt.JWTError as e:
        print(e)
        return None


def get_password_hash(password):
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password=pwd_bytes, salt=salt)
    return hashed_password.decode('utf-8')


def verify_password(plain_password, hashed_password):
    password_byte_enc = plain_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password=password_byte_enc, hashed_password=hashed_password_bytes)


def get_random_password_string(length: int):
    # A-Za-z0-9!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~の中からランダムにlength文字選択してパスワードを生成する
    # 半角大文字、小文字、数字、記号をそれぞれ1文字以上含む
    pass_chars = string.ascii_letters + string.digits + string.punctuation
    password = random.choice(string.ascii_lowercase)
    password += random.choice(string.ascii_uppercase)
    password += random.choice(string.digits)
    password += random.choice(string.punctuation)

    for i in range(length - 4):
        password += random.choice(pass_chars)

    password_list = list(password)
    random.SystemRandom().shuffle(password_list)
    password = ''.join(password_list)
    return password
