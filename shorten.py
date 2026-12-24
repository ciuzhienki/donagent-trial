"""Shortens text for places with little room, such as the title of a window."""


def shorten(text: str, width: int) -> str:
    """Return the text, cut to at most `width` characters. A cut text ends with "..."."""
    if len(text) <= width:
        return text
    if width < 3:
        return text[:width]
    return text[:width - 3] + "..."
