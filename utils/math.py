def clamp(value: int, minimum: int, maximum: int) -> int:
    return max(min(value, maximum), minimum)
