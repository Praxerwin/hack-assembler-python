"""File input and output shared by the two command-line entry points."""

import argparse
import sys
from pathlib import Path


def main(assemble):
    parser = argparse.ArgumentParser(description="Translate Hack ASM to machine code")
    parser.add_argument("source", type=Path, help="input .asm file")
    parser.add_argument("-o", "--output", type=Path, help="output .hack file")
    args = parser.parse_args()
    output = args.output or args.source.with_suffix(".hack")

    try:
        if args.source.suffix.lower() != ".asm":
            raise ValueError("expected an .asm file")
        if output.suffix.lower() != ".hack":
            raise ValueError("expected a .hack output file")
        if output.resolve() == args.source.resolve():
            raise ValueError("source and output must be different files")
        machine_code = assemble(args.source.read_text(encoding="utf-8-sig"))
        output.write_text(machine_code, encoding="ascii", newline="\n")
    except (OSError, ValueError) as error:
        print(f"Error: {args.source}: {error}", file=sys.stderr)
        return 1
    return 0
