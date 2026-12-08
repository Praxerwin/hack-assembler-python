import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "count.asm"
EXPECTED = (ROOT / "tests" / "count.hack").read_text(encoding="ascii")


class AssemblerContract:
    def test_reference_output(self):
        source = EXAMPLE.read_text(encoding="ascii")
        self.assertEqual(self.assemble(source), EXPECTED)

    def test_numeric_addresses_and_builtin_symbols(self):
        source = "@00000\n@32767\n@SP\n@R15\n@SCREEN\n@KBD"
        expected = [0, 32767, 0, 15, 16384, 24576]
        self.assertEqual(
            self.assemble(source).splitlines(),
            [f"{address:016b}" for address in expected],
        )

    def test_variables_are_allocated_in_order_and_reset_between_runs(self):
        self.assertEqual(
            self.assemble("@first\n@second\n@first").splitlines(),
            ["0000000000010000", "0000000000010001", "0000000000010000"],
        )
        self.assertEqual(self.assemble("@second"), "0000000000010000\n")

    def test_comments_spaces_and_optional_c_fields(self):
        self.assertEqual(
            self.assemble(" // note\n\n @ 2 // set A\n D = A ; JGT\n0\n"),
            "0000000000000010\n1110110000010001\n1110101010000000\n",
        )
        self.assertEqual(self.assemble("\n // no instructions\n"), "")

    def test_invalid_input_reports_source_line(self):
        cases = {
            "@32768": "0..32767",
            "@-1": "invalid A-instruction",
            "@٣": "invalid A-instruction",
            "(BAD": "invalid label",
            "(R0)": "predefined label",
            "D=E": "unknown comp",
            "X=D": "unknown dest",
            "D;JXX": "unknown jump",
            "D;": "missing jump",
        }
        for command, message in cases.items():
            with self.subTest(command=command):
                with self.assertRaisesRegex(ValueError, f"^2: .*{message}"):
                    self.assemble(f"// note\n{command}")
        with self.assertRaisesRegex(ValueError, "^3: .*duplicate"):
            self.assemble("(LOOP)\n@LOOP\n(LOOP)")

    def test_cli_writes_default_and_explicit_output(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "program.asm"
            source.write_bytes(EXAMPLE.read_bytes())
            output = Path(directory) / "custom.hack"
            for arguments, destination in (
                ([], source.with_suffix(".hack")),
                (["-o", str(output)], output),
            ):
                with self.subTest(destination=destination):
                    result = self.run_cli(source, *arguments)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(destination.read_bytes(), EXPECTED.encode("ascii"))

    def test_cli_reports_error_and_preserves_existing_output(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "bad.asm"
            source.write_text("// note\nD=E\n", encoding="ascii")
            output = source.with_suffix(".hack")
            output.write_bytes(b"existing data")
            result = self.run_cli(source)
            self.assertEqual(result.returncode, 1)
            self.assertIn(f"{source}: 2: unknown comp 'E'", result.stderr)
            self.assertEqual(output.read_bytes(), b"existing data")

    def run_cli(self, source, *arguments):
        return subprocess.run(
            [sys.executable, "-m", self.module, str(source), *arguments],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
