from collections.abc import Callable

from constants.format import (
    SYMBOL_ELLIPSIS,
    SYMBOL_EMPTY,
    SYMBOL_FILL,
    SYMBOL_NEWLINE,
    SYMBOL_PERCENT,
    SYMBOL_SPACE,
    SYMBOL_STAR,
)
from utils.math import clamp


def _format_name(name: str, length: int = 10) -> str:
    exceed = (len(name) > length)
    fill   = (length - len(name))
    return (
        (name[:(length - 1)] + SYMBOL_ELLIPSIS) if exceed else
        (name                + SYMBOL_SPACE * fill)
    )

def _format_bar(value: int, largest: int, length: int = 25) -> str:
    fill  = clamp(((value * length) // max(largest, 1)), 1, (length - 1))
    empty = (length - fill)
    return (
        (SYMBOL_FILL  * fill) +
        (SYMBOL_EMPTY * empty)
    )

def _format_percentage(value: int, total: int, width: int = 5) -> str:
    percentage = ((value * 100) / total)
    whole      = int(percentage)
    digits     = len(str(whole))
    decimals   = max(0, width - digits - 2)
    return f"{percentage:.{decimals}f}{SYMBOL_SPACE}{SYMBOL_PERCENT}"

def _format_stars(value: int, total: int) -> str:
    width = len(str(total))
    return f"{value:>{width}}{SYMBOL_SPACE}{SYMBOL_STAR}"

def format_record(records: dict, format: Callable[[str, int], str] = _format_percentage, spacing: int = 5) -> str:
    total     = sum   (records.values())
    most      = max   (records.values())
    ordered   = sorted(records.items(), key=lambda x: x[1], reverse=True)
    separator = (SYMBOL_SPACE * spacing)
    return SYMBOL_NEWLINE.join([(
        _format_name (name)        + separator +
        _format_bar  (value, most) + separator +
        format       (value, total)
    ) for name, value in ordered])