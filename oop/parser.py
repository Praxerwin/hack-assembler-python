"""Convert source lines to A-commands, C-commands and labels."""

from hack_format import DECIMAL, SYMBOL


class Parser:
    def __init__(self, source):
        self.source = source

    def parse(self):
        commands = []
        for line_number, raw_line in enumerate(self.source.splitlines(), 1):
            line = "".join(raw_line.split("//", 1)[0].split())
            if line:
                try:
                    kind, value = self._parse_command(line)
                except ValueError as error:
                    raise ValueError(f"{line_number}: {error}") from None
                commands.append((line_number, kind, value))
        return commands

    def _parse_command(self, line):
        if line.startswith("@"):
            operand = line[1:]
            if not (DECIMAL.fullmatch(operand) or SYMBOL.fullmatch(operand)):
                raise ValueError(f"invalid A-instruction {line!r}")
            return "A", operand

        if line.startswith("("):
            name = line[1:-1]
            if not line.endswith(")") or not SYMBOL.fullmatch(name):
                raise ValueError(f"invalid label {line!r}")
            return "L", name

        comp, jump_separator, jump = line.partition(";")
        if "=" in comp:
            dest, comp = comp.split("=", 1)
            if not dest:
                raise ValueError("missing destination before '='")
        else:
            dest = ""
        if jump_separator and not jump:
            raise ValueError("missing jump after ';'")
        return "C", (dest, comp, jump)
