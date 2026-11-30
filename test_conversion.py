import pytest
from conversion import m_to_ft, ft_to_m, c_to_f, f_to_c, kg_to_lb, lb_to_kg

# Meters to feet
def test_m_to_ft():
    assert m_to_ft(0) == 0
    assert pytest.approx(m_to_ft(1), 1e-5) == 3.28084

# Feet to meters
def test_ft_to_m():
    assert ft_to_m(0) == 0
    assert pytest.approx(ft_to_m(3.28084), 1e-5) == 1

# Celsius to Fahrenheit
def test_c_to_f():
    assert c_to_f(0) == 32
    assert pytest.approx(c_to_f(100), 1e-5) == 212

# Fahrenheit to Celsius
def test_f_to_c():
    assert f_to_c(32) == 0
    assert pytest.approx(f_to_c(212), 1e-5) == 100

# Kilograms to pounds
def test_kg_to_lb():
    assert kg_to_lb(0) == 0
    assert pytest.approx(kg_to_lb(1), 1e-5) == 2.20462

# Pounds to kilograms
def test_lb_to_kg():
    assert lb_to_kg(0) == 0
    assert pytest.approx(lb_to_kg(2.20462), 1e-5) == 1
