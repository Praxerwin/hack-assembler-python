import unittest

from oop.assembler import Assembler
from oop.code import Code
from oop.parser import Parser
from oop.symbol_table import SymbolTable
from tests.assembler_contract import AssemblerContract


class TestObjectOrientedAssembler(AssemblerContract, unittest.TestCase):
    module = "oop.assembler"
    assemble = staticmethod(Assembler().assemble)

    def test_parser(self):
        self.assertEqual(
            Parser("// comment\n (END) \n AMD = D|M ; JNE").parse(),
            [(2, "L", "END"), (3, "C", ("AMD", "D|M", "JNE"))],
        )

    def test_code(self):
        self.assertEqual(Code().encode_c("AMD", "D|M", "JNE"), "1111010101111101")

    def test_symbol_table_instances_are_independent(self):
        symbols = SymbolTable()
        symbols.add_label("end", 12)
        self.assertEqual(symbols.resolve("value"), 16)
        self.assertEqual(symbols.resolve("end"), 12)
        self.assertEqual(SymbolTable().resolve("end"), 16)
