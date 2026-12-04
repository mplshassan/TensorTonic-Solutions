def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    partial_a, partial_b, partial_c, og_val = 0, 0, 0, 0

    og_val = a * b + c

    partial_a = ((a + h) * b + c - og_val) / h
    partial_b = (a * (b + h) + c - og_val) / h
    partial_c = (a * b + (c + h) - og_val) / h

    return (og_val, partial_a, partial_b, partial_c)
    
