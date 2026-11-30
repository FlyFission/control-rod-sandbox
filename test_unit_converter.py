import pytest

def test_temperature_conversion():
    from unit_converter import celsius_to_fahrenheit
    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_fahrenheit(100) == 212.0
    assert celsius_to_fahrenheit(-40) == -40.0
