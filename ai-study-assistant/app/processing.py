import re
from typing import List


def clean_whitespace(text: str) -> str:
    # normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def chunk_text(text: str, max_tokens_approx: int = 800, overlap: int = 50) -> List[str]:
    # simple chunker by words (approx tokens)
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        j = i + max_tokens_approx
        chunk_words = words[i:j]
        chunks.append(" ".join(chunk_words))
        i = j - overlap
    return chunks