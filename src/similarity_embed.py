from sentence_transformers import SentenceTransformer, util

# load model once
_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_similarity(text1: str, text2: str) -> float:
    if not text1 or not text2:
        return 0.0

    embeddings = _model.encode([text1, text2], convert_to_tensor=True)
    sim = util.pytorch_cos_sim(embeddings[0], embeddings[1]).item()
    return float(sim)
