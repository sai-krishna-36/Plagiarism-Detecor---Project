from src.preprocess import normalize_text, get_shingles

# Compute Jaccard similarity between two texts
def jaccard_similarity(text1: str, text2: str, k: int = 5) -> float:
    n1 = normalize_text(text1)
    n2 = normalize_text(text2)

    s1 = get_shingles(n1, k)
    s2 = get_shingles(n2, k)

    if not s1 or not s2:
        return 0.0

    intersection = len(s1.intersection(s2))
    union = len(s1.union(s2))

    return intersection / union if union > 0 else 0.0
