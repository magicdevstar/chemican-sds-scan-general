from typing import Optional

from pydantic import BaseModel


class LoginResponse(BaseModel):
    access_token: Optional[str] = None
    token_type: Optional[str] = None
    is_tfa: Optional[bool] = None
    tfa_phone_number: Optional[str] = None
    tfa_token: Optional[str] = None


class Login2FaBody(BaseModel):
    tfa_token: str
    id_token: str
