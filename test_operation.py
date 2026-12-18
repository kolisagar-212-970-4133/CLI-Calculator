import unittest

from operation import calcy


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        for op, expected in {"add": 7, "sub": 3, "mul": 10, "div": 2.5,
                             "mod": 1, "pow": 25}.items():
            with self.subTest(operation=op):
                self.assertEqual(calcy(op, 5, 2), expected)

    def test_unknown_operation(self):
        self.assertEqual(calcy("unknown", 1, 2), "Invalid operation")

    def test_zero_divisor(self):
        for op in ("div", "mod"):
            with self.subTest(operation=op), self.assertRaises(ZeroDivisionError):
                calcy(op, 1, 0)
