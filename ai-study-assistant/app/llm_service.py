import os
from typing import List, Dict
from .core import settings
import openai
import numpy as np
import faiss
from openai import RateLimitError, OpenAIError

# Initialize client
client = openai.OpenAI(api_key=settings.openai_api_key)

# ----------------------------
# Text Summarization Function
# ----------------------------
def summarize_text(text: str) -> str:
    """
    Summarizes a large text into study notes, bullet points, and key terms.
    Handles rate limits gracefully.
    """
    prompt = (
        "You are an assistant that converts a long technical or educational text "
        "into concise study notes. Provide a short summary (2-3 lines), then 5-8 bullet points "
        "covering main ideas, and finally 3-5 'key terms' with short definitions. "
        "Keep language simple and precise. Source text:\n" + text
    )

    try:
        resp = client.chat.completions.create(
            model=settings.openai_model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=600,
            temperature=0.2,
        )
        return resp.choices[0].message.content.strip()
    except RateLimitError:
        return "[OpenAI quota exceeded. Please try later or check your plan.]"
    except OpenAIError as e:
        return f"[OpenAI error: {str(e)}]"

# ----------------------------
# Quiz Generation Function
# ----------------------------
def generate_quiz(text: str, num_questions: int = 8) -> List[Dict]:
    """
    Generates a quiz from text. Returns list of question dicts.
    """
    prompt = (
        f"Create {num_questions} quiz questions from the following text. "
        "Mix multiple-choice (with 4 options), and short-answer questions. For multiple choice, mark the correct option. "
        "Return output as JSON array of objects with fields: type, question, options (if mcq), answer, explanation (1-2 lines). Source text:\n"
        + text
    )
    try:
        resp = client.chat.completions.create(
            model=settings.openai_model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=900,
            temperature=0.3,
        )
        raw = resp.choices[0].message.content.strip()
        import json
        return json.loads(raw)
    except RateLimitError:
        return [{"type": "error", "question": "OpenAI quota exceeded", "answer": "", "explanation": ""}]
    except (OpenAIError, json.JSONDecodeError) as e:
        return [{"type": "error", "question": f"OpenAI error: {str(e)}", "answer": "", "explanation": ""}]

# ----------------------------
# Embedding + Vector Store
# ----------------------------
def embed_texts(texts: List[str], embedding_model: str = None) -> List[List[float]]:
    model = embedding_model or settings.embedding_model
    r = client.embeddings.create(input=texts, model=model)
    return [item["embedding"] for item in r["data"]]

class SimpleVectorStore:
    def __init__(self, dim: int):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.metadatas = []

    def add(self, vectors: List[List[float]], metadatas: List[dict]):
        arr = np.array(vectors).astype("float32")
        self.index.add(arr)
        self.metadatas.extend(metadatas)

    def query(self, vector: List[float], top_k: int = 3):
        v = np.array([vector]).astype("float32")
        D, I = self.index.search(v, top_k)
        results = []
        for idx in I[0]:
            if idx < len(self.metadatas):
                results.append(self.metadatas[idx])
        return results
