import unittest

from fp.assembler import assemble
from fp.code import encode_c
from fp.parser import parse
from fp.symbol_table import collect_labels, resolve_addresses
from tests.assembler_contract import AssemblerContract


class TestFunctionalAssembler(AssemblerContract, unittest.TestCase):
    module = "fp.assembler"
    assemble = staticmethod(assemble)

    def test_parser(self):
        self.assertEqual(
            parse("// comment\n (END) \n AMD = D|M ; JNE"),
            ((2, "L", "END"), (3, "C", ("AMD", "D|M", "JNE"))),
        )

    def test_code(self):
        self.assertEqual(encode_c("AMD", "D|M", "JNE"), "1111010101111101")

    def test_resolving_variables_does_not_change_label_table(self):
        commands = parse("@value\n(END)\n@END")
        labels = collect_labels(commands)
        original = labels.copy()
        self.assertEqual(resolve_addresses(commands, labels), ((1, "A", 16), (3, "A", 1)))
        self.assertEqual(labels, original)
