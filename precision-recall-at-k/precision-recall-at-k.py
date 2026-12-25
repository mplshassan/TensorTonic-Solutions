def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    R_k = len([a for a in recommended[:k] if a in relevant])
    T = len(relevant)
    K = len(recommended)

    precision_at_k = R_k / k
    recall_at_K = R_k / T

    return [precision_at_k, recall_at_K]