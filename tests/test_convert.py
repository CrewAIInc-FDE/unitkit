import unittest

from unitkit import celsius_to_fahrenheit, km_to_miles, parse_duration


class ConvertTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_km_to_miles(self):
        self.assertEqual(km_to_miles(10), 6)

    def test_parse_duration_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_parse_duration_seconds(self):
        self.assertEqual(parse_duration("90s"), 90)
        self.assertEqual(parse_duration("1m30s"), 90)
        self.assertEqual(parse_duration("2h5s"), 7205)
        self.assertEqual(parse_duration("5s"), 5)
        self.assertEqual(parse_duration("0s"), 0)


if __name__ == "__main__":
    unittest.main()
