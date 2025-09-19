import re
from typing import List
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize, sent_tokenize

# load NLTK resources
_stopwords = set(stopwords.words("english"))
_lemmatizer = WordNetLemmatizer()

# Normalize and clean text
def normalize_text(text: str, do_lemmatize: bool = False) -> str:
    # lowercase
    text = text.lower()
    # remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()
    # remove punctuation/symbols
    text = re.sub(r"[^\w\s]", " ", text)
    # tokenize
    tokens = word_tokenize(text)
    if do_lemmatize:
        tokens = [_lemmatizer.lemmatize(t) for t in tokens if t not in _stopwords]
    else:
        tokens = [t for t in tokens if t not in _stopwords]
    return " ".join(tokens)

# Create shingles (k-word sequences)
def get_shingles(text: str, k: int = 5) -> set:
    tokens = text.split()
    if len(tokens) < k:
        return set()
    return {" ".join(tokens[i:i+k]) for i in range(len(tokens)-k+1)}

# Split text into chunks (useful for embeddings)
def chunk_sentences(text: str, max_sentences: int = 50) -> List[str]:
    sents = sent_tokenize(text)
    chunks, cur = [], []
    for s in sents:
        cur.append(s)
        if len(cur) >= max_sentences:
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    return chunks
