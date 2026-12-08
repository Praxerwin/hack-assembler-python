"""Build a label table and resolve addresses without changing the inputs."""

from hack_format import DECIMAL, PREDEFINED


def collect_labels(commands):
    symbols = PREDEFINED.copy()
    rom_address = 0
    for line_number, kind, value in commands:
        if kind == "L":
            if value in symbols:
                raise ValueError(f"{line_number}: duplicate or predefined label {value!r}")
            symbols[value] = rom_address
        else:
            rom_address += 1
    return symbols


def resolve_addresses(commands, labels):
    symbols = labels.copy()
    next_variable = 16
    instructions = []
    for line_number, kind, value in commands:
        if kind == "L":
            continue
        if kind == "A":
            if DECIMAL.fullmatch(value):
                value = int(value.lstrip("0") or "0")
            else:
                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1
                value = symbols[value]
        instructions.append((line_number, kind, value))
    return tuple(instructions)
