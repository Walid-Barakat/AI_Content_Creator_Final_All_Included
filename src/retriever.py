"""
retriever.py

Builds and queries the vector index for source-aware RAG retrieval.
"""

from pathlib import Path
from typing import List, Dict
import json

from document_processor import DocumentProcessor
from chunker import MarkdownChunker
from embedding_service import EmbeddingService
from vector_store import LocalVectorStore


class RAGRetriever:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.processor = DocumentProcessor(project_root)
        self.chunker = MarkdownChunker()
        self.embedder = EmbeddingService()
        self.store = LocalVectorStore(str(self.project_root / 'vector_db' / 'chroma'))

    def rebuild_index(self) -> Dict[str, int]:
        primary = self.processor.load_markdown_files('knowledge_base/primary', 'primary')
        secondary = self.processor.load_markdown_files('knowledge_base/secondary', 'secondary')
        docs = primary + secondary
        all_chunks = []
        for doc in docs:
            all_chunks.extend(self.chunker.chunk_document(doc.path, doc.source_type, doc.content))

        if not all_chunks:
            return {"documents": len(docs), "chunks": 0}

        texts = [c.text for c in all_chunks]
        embeddings = self.embedder.embed_texts(texts)
        ids = [c.chunk_id for c in all_chunks]
        metadatas = [{
            "source_path": c.source_path,
            "source_type": c.source_type,
            "heading": c.heading,
            "word_count": c.word_count,
        } for c in all_chunks]
        self.store.add(ids, texts, embeddings, metadatas)
        return {"documents": len(docs), "chunks": len(all_chunks)}

    def retrieve(self, query: str, top_k: int = 5) -> List[Dict]:
        query_embedding = self.embedder.embed_query(query)
        results = self.store.query(query_embedding, top_k=top_k)
        self._log_retrieval(query, results)
        return results

    def _log_retrieval(self, query: str, results: List[Dict]) -> None:
        log_dir = self.project_root / 'outputs' / 'retrieval_logs'
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / 'latest_retrieval_log.json'
        payload = {"query": query, "results": results}
        log_file.write_text(json.dumps(payload, indent=2, default=str), encoding='utf-8')
