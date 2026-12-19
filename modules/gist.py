from constants.gist import (
    SYMBOL_ELLIPSIS,
    SYMBOL_EMPTY,
    SYMBOL_FILL,
    SYMBOL_NEWLINE,
    SYMBOL_SPACE,
)


def gist_format(records: dict, spacing: int = 5) -> str:
    total     = sum   (records.values())
    most      = max   (records.values())
    ordered   = sorted(records.items(), key=lambda x: x[1], reverse=True)
    separator = (SYMBOL_SPACE * spacing)
    return SYMBOL_NEWLINE.join([(
        _gist_format_name (name)        + separator +
        _gist_format_bar  (value, most) + separator +
        _gist_format_value(value, total)
    ) for name, value in ordered])

def _gist_format_name(name: str, length: int = 10) -> str:
    exceed = (len(name) > length)
    fill   = (length - len(name))
    return (
        (name[:(length - 1)] + SYMBOL_ELLIPSIS) if exceed else
        (name                + SYMBOL_SPACE * fill)
    )

def _gist_format_bar(value: int, max: int, length: int = 30) -> str:
    fill  = min(((value * length) // max), (length - 1))
    empty = (length - fill)
    return (
        (SYMBOL_FILL  * fill) +
        (SYMBOL_EMPTY * empty)
    )

def _gist_format_value(value: int, total: int, width: int = 5) -> str:
    percentage = (value / total)
    whole      = int(percentage * 100)
    digits     = len(str(whole))
    decimals   = max(0, width - digits - 2)
    return f"{percentage:.{decimals}%}"
