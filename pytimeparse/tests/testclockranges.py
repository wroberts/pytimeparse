"""Range checks for colon-separated clock durations."""

import unittest

from pytimeparse import parse


class TestClockRanges(unittest.TestCase):
    def test_rejects_out_of_range_clock_fields(self):
        for value in (
            "1:60",
            "1:99",
            "-1:60.5",
            ":60",
            "0:99:59",
            "0:59:99",
            "0:99:99",
            "2 days, 4:60:02",
            "1:24:00:00",
            "1-24:00:00",
            "1-00:60:00",
            "1:00:00:60",
            "١:٦٠",
            "٥:9٥",
        ):
            for granularity in ("seconds", "minutes"):
                with self.subTest(value=value, granularity=granularity):
                    self.assertIsNone(parse(value, granularity=granularity))

    def test_preserves_in_range_clocks_and_named_units(self):
        for value, expected in (
            ("99:59", 5999),
            ("-1:59.5", -119.5),
            (":59", 59),
            ("25:59:59", 93599),
            ("2 days, 25:59:59", 266399),
            ("1:23:59:59", 172799),
            ("1-23:59:59", 172799),
            ("١:٥٩", 119),
            ("90m 90s", 5490),
        ):
            with self.subTest(value=value):
                self.assertEqual(parse(value), expected)
        self.assertEqual(parse("99:59", granularity="minutes"), 359940)
        self.assertEqual(parse("99:59.5", granularity="minutes"), 5999.5)
