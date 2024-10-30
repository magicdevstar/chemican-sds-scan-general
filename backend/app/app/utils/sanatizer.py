def escape_html(text):
    html_escape_table = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        "'": "&#39;",
        '"': "&quot;",
    }

    for key, value in html_escape_table.items():
        text = text.replace(key, value)

    return text