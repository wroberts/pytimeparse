import unittest

from pytimeparse import parse


class TestFractionalSeconds(unittest.TestCase):
    def test_fractional_units_with_decimal_seconds(self):
        for text, expected in [
            ("4.1m0.0s", 246.0),
            ("4.1m0.1s", 246.1),
            ("4.1h0.0s", 14760.0),
            ("8.2h0.0s", 29520.0),
            ("0.1m0.2s", 6.2),
        ]:
            for prefix, sign in [("", 1), ("+", 1), ("-", -1)]:
                with self.subTest(text=prefix + text):
                    result = parse(prefix + text)
                    self.assertEqual(result, sign * expected)
                    self.assertIsInstance(result, float)
