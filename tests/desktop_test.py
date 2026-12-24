import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).parents[1] / "apps" / "desktop" / "diagnostic_parser.py"
SPEC = importlib.util.spec_from_file_location("diagnostic_parser", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DesktopDiagnosticTests(unittest.TestCase):
    def test_parses_model_and_firmware(self):
        self.assertEqual(
            MODULE.parse_report("# report\nmodel=PS4 Fat\nfirmware=11.00\n"),
            {"model": "PS4 Fat", "firmware": "11.00"},
        )

    def test_allows_one_field(self):
        self.assertEqual(MODULE.parse_report("firmware=9.00"), {"firmware": "9.00"})

    def test_accepts_model_code_matching_family(self):
        self.assertEqual(
            MODULE.parse_report("model=PS4 Pro\nmodel_code=CUH-7216B\nfirmware=13.52\nfirmware_source=system-settings"),
            {"model": "PS4 Pro", "model_code": "CUH-7216B", "firmware": "13.52", "firmware_source": "system-settings"},
        )

    def test_rejects_model_code_family_mismatch(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("model=PS4 Fat\nmodel_code=CUH-2216B")

    def test_rejects_unknown_model_code(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("model_code=CUH-9916B")

    def test_rejects_bad_firmware_source(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("firmware_source=internet")

    def test_rejects_duplicate(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("model=PS4 Fat\nmodel=PS4 Pro")

    def test_rejects_unknown_field(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("serial=123")

    def test_rejects_invalid_model(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("model=PS5")

    def test_rejects_invalid_firmware(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("firmware=11.x")

    def test_rejects_empty_and_oversized(self):
        with self.assertRaises(ValueError):
            MODULE.parse_report("  # only comment")
        with self.assertRaises(ValueError):
            MODULE.parse_report("x" * 4097)


if __name__ == "__main__":
    unittest.main()
