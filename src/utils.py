from src.similarity_jaccard import jaccard_similarity
from src.similarity_tfidf import tfidf_similarity
from src.similarity_embed import embed_similarity

# thresholds (tune as needed)
THRESHOLDS = {
    "jaccard": 0.3,   # 30% overlap
    "tfidf": 0.4,     # 40% similarity
    "embed": 0.75     # 75% semantic similarity
}

def compare_documents(text1: str, text2: str) -> dict:
    """Compute all similarity scores and flag plagiarism."""
    scores = {
        "jaccard": jaccard_similarity(text1, text2, k=3),
        "tfidf": tfidf_similarity(text1, text2),
        "embed": embed_similarity(text1, text2)
    }

    flags = {
        name: (score >= THRESHOLDS[name]) for name, score in scores.items()
    }

    return {"scores": scores, "flags": flags}

def report(result: dict) -> str:
    """Generate a readable plagiarism report."""
    lines = []
    for name, score in result["scores"].items():
        status = "POSSIBLE PLAGIARISM" if result["flags"][name] else "OK"
        lines.append(f"{name.upper():<8} | Score: {score:.3f} | {status}")
    return "\n".join(lines)
