from typing import List

from app.constant.enum import Permission


def verify_permission(expected: List[Permission], actual: List[str]):
    if Permission.ALL_PRIVILEGES.value in actual:
        return True

    for permission in expected:
        if permission.value not in actual:
            return False

    return True
