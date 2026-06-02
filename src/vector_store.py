"""
vector_store.py

Local vector store abstraction for the future RAG extension.
Uses ChromaDB when installed. Includes an in-memory fallback for demo mode.
"""

from typing import List, Dict, Any
import math


class LocalVectorStore:
    def __init__(self, persist_path: str = "vector_db/chroma", collection_name: str = "energy_content_kb"):
        self.persist_path = persist_path
        self.collection_name = collection_name
        self._fallback_items = []
        self._collection = None
        try:
            import chromadb
            self._client = chromadb.PersistentClient(path=persist_path)
            self._collection = self._client.get_or_create_collection(collection_name)
        except Exception:
            self._client = None
            self._collection = None

    def add(self, ids: List[str], documents: List[str], embeddings: List[List[float]], metadatas: List[Dict[str, Any]]):
        if self._collection is not None:
            self._collection.add(ids=ids, documents=documents, embeddings=embeddings, metadatas=metadatas)
            return
        for i, doc, emb, meta in zip(ids, documents, embeddings, metadatas):
            self._fallback_items.append({"id": i, "document": doc, "embedding": emb, "metadata": meta})

    def query(self, query_embedding: List[float], top_k: int = 5) -> List[Dict[str, Any]]:
        if self._collection is not None:
            result = self._collection.query(query_embeddings=[query_embedding], n_results=top_k)
            rows = []
            for idx, doc_id in enumerate(result.get('ids', [[]])[0]):
                rows.append({
                    "id": doc_id,
                    "document": result.get('documents', [[]])[0][idx],
                    "metadata": result.get('metadatas', [[]])[0][idx],
                    "distance": result.get('distances', [[]])[0][idx] if result.get('distances') else None,
                })
            return rows
        scored = []
        for item in self._fallback_items:
            score = self._cosine(query_embedding, item['embedding'])
            scored.append({**item, "score": score})
        scored.sort(key=lambda x: x['score'], reverse=True)
        return scored[:top_k]

    def _cosine(self, a, b):
        dot = sum(x*y for x, y in zip(a, b))
        na = math.sqrt(sum(x*x for x in a)) or 1.0
        nb = math.sqrt(sum(y*y for y in b)) or 1.0
        return dot / (na * nb)
