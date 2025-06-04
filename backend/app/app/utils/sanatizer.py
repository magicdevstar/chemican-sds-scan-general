def escape_html(text):
    html_escape_table = {
        "<": "&lt;",
        ">": "&gt;",
        "'": "&#39;",
        '"': "&quot;",
    }

    for key, value in html_escape_table.items():
        text = text.replace(key, value)

    return text

def escape_html_for_outlook(text: str) -> str:
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#39;")
            .replace("|", "&#124;")
            .replace("~", "&#126;")
            .replace("\\", "&#92;")
            .replace(".", "&#46;")
    )
