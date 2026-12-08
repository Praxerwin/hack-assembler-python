"""Assemble Hack programs by composing pure functions."""

from cli import main
from fp.code import encode_a, encode_c
from fp.parser import parse
from fp.symbol_table import collect_labels, resolve_addresses


def encode_instruction(instruction):
    line_number, kind, value = instruction
    try:
        if kind == "A":
            return encode_a(value)
        return encode_c(*value)
    except ValueError as error:
        raise ValueError(f"{line_number}: {error}") from None


def assemble(source):
    commands = parse(source)
    labels = collect_labels(commands)
    instructions = resolve_addresses(commands, labels)
    return "".join(encode_instruction(command) + "\n" for command in instructions)


if __name__ == "__main__":
    raise SystemExit(main(assemble))
