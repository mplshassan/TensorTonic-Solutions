import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """

    coefficients = coefficients[::-1]

    og_point = coefficients[0]
    pertubed_point = coefficients[0]

    for a in coefficients[1:]:
        og_point = og_point * x + a
        pertubed_point = pertubed_point * (x + h) + a


    forward_diff = (pertubed_point - og_point) / h

    return (og_point, pertubed_point, forward_diff)

    
