from typing import Annotated

from pydantic import AfterValidator, EmailStr

from app.utils.sanatizer import escape_html

# This type receives input from the user, validates it, and then holds the sanitized values.

SanitizedStr = Annotated[
    str,
    AfterValidator(lambda x: escape_html(x)),
]

SanitizedEmailStr = Annotated[
    EmailStr,
    AfterValidator(lambda x: escape_html(x)),
]
