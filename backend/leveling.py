import math


def xp_to_level(xp: int) -> int:
    """RPG-style curve: level grows with sqrt of XP."""
    return max(1, math.floor(math.sqrt(max(xp, 0) / 50)) + 1)


def xp_for_next_level(current_level: int) -> int:
    return (current_level ** 2) * 50
