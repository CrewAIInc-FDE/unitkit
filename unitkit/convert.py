"""Unit conversions. Synthetic sample code with deliberate gaps for the demo issues."""

import re

_DURATION_PART = re.compile(r"(\d+)([hm])")


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert degrees Fahrenheit to degrees Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> int:
    """Convert kilometres to miles."""
    return round(km * 0.621371)


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m' into a number of seconds."""
    total = 0
    for amount, unit in _DURATION_PART.findall(text.strip().lower()):
        if unit == "h":
            total += int(amount) * 3600
        elif unit == "m":
            total += int(amount) * 60
    return total
