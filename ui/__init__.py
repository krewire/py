import html


def escape_html(text: str) -> str:
    return html.escape(text, quote=True)


def render_element(tag: str, text: str) -> str:
    return f"<{tag}>{escape_html(text)}</{tag}>"
