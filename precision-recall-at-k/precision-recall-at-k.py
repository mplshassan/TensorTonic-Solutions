def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    hits = len([a for a in recommended[:k] if a in relevant])
    num_relevant = len(relevant)

    precision_at_k = hits / k
    recall_at_k = hits / num_relevant

    return [precision_at_k, recall_at_k]