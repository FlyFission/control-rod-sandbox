"""Tests for unit_converter module."""

import pytest
from unit_converter import (
    m_to_ft,
    ft_to_m,
    c_to_f,
    f_to_c,
    kg_to_lb,
    lb_to_kg,
)


@pytest.mark.parametrize("m, expected", [
    (0, 0),
    (1, 3.280839895013123),
    (10, 32.80839895013123),
])
def test_m_to_ft(m, expected):
    assert m_to_ft(m) == pytest.approx(expected, rel=1e-9)


@pytest.mark.parametrize("f, expected", [
    (0, 0),
    (3.280839895013123, 1),
    (32.80839895013123, 10),
])
def test_ft_to_m(f, expected):
    assert ft_to_m(f) == pytest.approx(expected, rel=1e-9)


@pytest.mark.parametrize("c, expected", [
    (0, 32),
    (100, 212),
    (-40, -40),
])
def test_c_to_f(c, expected):
    assert c_to_f(c) == pytest.approx(expected, rel=1e-9)


@pytest.mark.parametrize("f, expected", [
    (32, 0),
    (212, 100),
    (-40, -40),
])
def test_f_to_c(f, expected):
    assert f_to_c(f) == pytest.approx(expected, rel=1e-9)


@pytest.mark.parametrize("kg, expected", [
    (0, 0),
    (1, 2.2046226218487757),
    (10, 22.046226218487757),
])
def test_kg_to_lb(kg, expected):
    assert kg_to_lb(kg) == pytest.approx(expected, rel=1e-9)


@pytest.mark.parametrize("lb, expected", [
    (0, 0),
    (2.2046226218487757, 1),
    (22.046226218487757, 10),
])
def test_lb_to_kg(lb, expected):
    assert lb_to_kg(lb) == pytest.approx(expected, rel=1e-9)
