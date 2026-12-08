"""Assemble Hack programs using Parser, Code and SymbolTable objects."""

from cli import main
from oop.code import Code
from oop.parser import Parser
from oop.symbol_table import SymbolTable


class Assembler:
    def assemble(self, source):
        commands = Parser(source).parse()
        symbols = SymbolTable()
        code = Code()

        # First pass: count ROM addresses and register labels.
        rom_address = 0
        for line_number, kind, value in commands:
            if kind == "L":
                try:
                    symbols.add_label(value, rom_address)
                except ValueError as error:
                    raise ValueError(f"{line_number}: {error}") from None
            else:
                rom_address += 1

        # Second pass: resolve A-operands and encode instructions.
        machine_code = []
        for line_number, kind, value in commands:
            try:
                if kind == "A":
                    machine_code.append(code.encode_a(symbols.resolve(value)) + "\n")
                elif kind == "C":
                    machine_code.append(code.encode_c(*value) + "\n")
            except ValueError as error:
                raise ValueError(f"{line_number}: {error}") from None
        return "".join(machine_code)


if __name__ == "__main__":
    raise SystemExit(main(Assembler().assemble))
