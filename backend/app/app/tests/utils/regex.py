import re

from app.utils.regex import disallow_characters


def test_disallow_characters():
    assert re.search(disallow_characters([","]), "abc") is not None
    assert re.search(disallow_characters([","]), ",abc") is None
    assert re.search(disallow_characters([","]), "ab,c") is None
    assert re.search(disallow_characters([","]), "abc,") is None
    assert re.search(disallow_characters([","]), "") is not None
    assert re.search(disallow_characters(["a", "b"]), "a") is None
    assert re.search(disallow_characters(["a", "b"]), "b") is None
    assert re.search(disallow_characters(["a", "b"]), "c") is not None
