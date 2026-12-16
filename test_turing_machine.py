import unittest

from turing_machine import (
    build_0n1n2n_machine,
    build_binary_increment_machine,
    build_palindrome_machine,
)


class TestTuringMachines(unittest.TestCase):
    def test_0n1n2n_accepts_valid_strings(self) -> None:
        tm = build_0n1n2n_machine()
        for valid in ("012", "001122", "000111222"):
            accepted, _, _ = tm.run(valid)
            self.assertTrue(accepted, f"Expected {valid} to be accepted")

    def test_0n1n2n_rejects_invalid_strings(self) -> None:
        tm = build_0n1n2n_machine()
        for invalid in ("", "01", "00112", "01122", "021", "00122"):
            accepted, _, _ = tm.run(invalid)
            self.assertFalse(accepted, f"Expected {invalid} to be rejected")

    def test_binary_increment(self) -> None:
        tm = build_binary_increment_machine()
        cases = [("0", "1"), ("1", "10"), ("101", "110"), ("1111", "10000")]
        for inp, expected in cases:
            accepted, _, tape = tm.run(inp)
            self.assertTrue(accepted)
            self.assertEqual(tape, expected)

    def test_palindrome(self) -> None:
        tm = build_palindrome_machine()
        for valid in ("", "0", "1", "00", "101", "1001", "11011"):
            accepted, _, _ = tm.run(valid)
            self.assertTrue(accepted, f"Expected {valid!r} to be accepted")
        for invalid in ("01", "100", "1010"):
            accepted, _, _ = tm.run(invalid)
            self.assertFalse(accepted, f"Expected {invalid!r} to be rejected")


if __name__ == "__main__":
    unittest.main()
