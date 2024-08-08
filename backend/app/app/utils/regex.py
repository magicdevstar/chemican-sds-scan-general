from typing import List

no_comma = r"^[^,]*$"
non_empty_no_comma = r"^[^,]+$"


def disallow_characters(values: List[str]) -> str:
    characters = "".join(values)
    return fr"^[^{characters}]*$"
