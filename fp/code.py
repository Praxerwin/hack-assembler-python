"""Pure functions for encoding A- and C-instructions."""

from hack_format import COMP, DEST, JUMP


def encode_a(address):
    if not 0 <= address <= 32767:
        raise ValueError("A-instruction address must be in 0..32767")
    return f"{address:016b}"


def encode_c(dest, comp, jump):
    if comp not in COMP:
        raise ValueError(f"unknown comp {comp!r}")
    if dest not in DEST:
        raise ValueError(f"unknown dest {dest!r}")
    if jump not in JUMP:
        raise ValueError(f"unknown jump {jump!r}")
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]
