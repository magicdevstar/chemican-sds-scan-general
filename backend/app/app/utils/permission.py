from typing import List

from app.constant.enum import Permission


def has_permission(expected: List[Permission], actual: List[Permission]):
    if Permission.ALL_PRIVILEGES in actual:
        return True

    for permission in expected:
        if permission not in actual:
            return False

    return True
