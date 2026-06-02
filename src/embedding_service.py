"""
embedding_service.py

Embedding service for the future RAG extension.
Uses sentence-transformers locally when available. Falls back to deterministic
hash-based vectors for demo and classroom environments.
"""

from typing import List
import hashlib
import math


class EmbeddingService:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2", demo_fallback: bool = True):
        self.model_name = model_name
        self.demo_fallback = demo_fallback
        self._model = None

    def _load_model(self):
        if self._model is not None:
            return self._model
        try:
            from sentence_transformers import SentenceTransformer
            self._model = SentenceTransformer(self.model_name)
            return self._model
        except Exception:
            if not self.demo_fallback:
                raise
            return None

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        model = self._load_model()
        if model is not None:
            vectors = model.encode(texts, normalize_embeddings=True)
            return [v.tolist() for v in vectors]
        return [self._hash_embedding(text) for text in texts]

    def embed_query(self, query: str) -> List[float]:
        return self.embed_texts([query])[0]

    def _hash_embedding(self, text: str, dim: int = 128) -> List[float]:
        vector = [0.0] * dim
        for token in text.lower().split():
            h = int(hashlib.sha256(token.encode('utf-8')).hexdigest(), 16)
            idx = h % dim
            vector[idx] += 1.0
        norm = math.sqrt(sum(x*x for x in vector)) or 1.0
        return [x / norm for x in vector]
