from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# lighter normalization for TF-IDF (keep stopwords)
def _light_normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def tfidf_similarity(text1: str, text2: str) -> float:
    n1 = _light_normalize(text1)
    n2 = _light_normalize(text2)

    if not n1 or not n2:
        return 0.0

    try:
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform([n1, n2])
        sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return float(sim)
    except ValueError:
        return 0.0
