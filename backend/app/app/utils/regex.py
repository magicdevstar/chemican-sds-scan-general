from typing import List

def disallow_characters(values: List[str]) -> str:
    characters = "".join(values)
    return fr"^[^{characters}]*$"
