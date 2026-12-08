"""Store ROM labels and allocate RAM addresses for variables."""

from hack_format import DECIMAL, PREDEFINED


class SymbolTable:
    def __init__(self):
        self.addresses = PREDEFINED.copy()
        self.next_variable = 16

    def add_label(self, name, address):
        if name in self.addresses:
            raise ValueError(f"duplicate or predefined label {name!r}")
        self.addresses[name] = address

    def resolve(self, operand):
        if DECIMAL.fullmatch(operand):
            return int(operand.lstrip("0") or "0")
        if operand not in self.addresses:
            self.addresses[operand] = self.next_variable
            self.next_variable += 1
        return self.addresses[operand]
