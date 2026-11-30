"""Unit conversion module using only Python standard library."""


def m_to_ft(m: float) -> float:
    """Convert meters to feet."""
    return m * 3.280839895013123


def ft_to_m(f: float) -> float:
    """Convert feet to meters."""
    return f / 3.280839895013123


def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


def f_to_c(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def kg_to_lb(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.2046226218487757


def lb_to_kg(lb: float) -> float:
    """Convert pounds to kilograms."""
    return lb / 2.2046226218487757
