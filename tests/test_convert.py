import unittest

from unitkit import celsius_to_fahrenheit, fahrenheit_to_celsius, km_to_miles, parse_duration


class ConvertTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(212), 100)

    def test_km_to_miles(self):
        self.assertEqual(km_to_miles(10), 6)

    def test_parse_duration_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)


if __name__ == "__main__":
    unittest.main()
