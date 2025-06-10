import pytest
from fastapi.testclient import TestClient
from app.utils.sanatizer import escape_html_for_outlook

@pytest.mark.parametrize(
    ["password", "sanitized_password"],
    [
        pytest.param("11aaAA&&", "11aaAA&amp;&amp;", id="Escape ampersands"),
        pytest.param("11aaAA<<", "11aaAA&lt;&lt;", id="Escape less than"),
        pytest.param("11aaAA>>", "11aaAA&gt;&gt;", id="Escape greater than"),
        pytest.param("11aaAA''", "11aaAA&#39;&#39;", id="Escape single quote"),
        pytest.param('11aaAA""', "11aaAA&quot;&quot;", id="Escape double quote"),
        pytest.param("11aaAA||", "11aaAA&#124;&#124;", id="Escape pipe"),
        pytest.param("11aaAA~~", "11aaAA&#126;&#126;", id="Escape tilde"),
        pytest.param("11aaAA\\\\", "11aaAA&#92;&#92;", id="Escape backslash"),
        pytest.param("11aaAA..", "11aaAA&#46;&#46;", id="Escape dot"),
        pytest.param("11aaAA!!", "11aaAA!!", id="No escape needed"),
    ],
)
def test_post_sds_get_signed_url(
    client: TestClient,
    password,
    sanitized_password,
) -> None:
    assert escape_html_for_outlook(password) == sanitized_password
