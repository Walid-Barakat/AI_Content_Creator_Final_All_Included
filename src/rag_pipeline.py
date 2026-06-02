"""
rag_pipeline.py

Advanced future-scope RAG pipeline that extends the MVP pipeline.
"""

from pathlib import Path
from typing import List

from llm_integration import LLMClient
from prompt_templates import ContentRequest, BASE_SYSTEM_PROMPT, TEMPLATES
from retriever import RAGRetriever
from quality_checker import QualityChecker


class RAGContentPipeline:
    def __init__(self, project_root: str, demo_mode: bool = True):
        self.project_root = Path(project_root)
        self.retriever = RAGRetriever(project_root)
        self.llm = LLMClient(demo_mode=demo_mode)
        self.quality_checker = QualityChecker()

    def rebuild_index(self):
        return self.retriever.rebuild_index()

    def generate_with_rag(self, request: ContentRequest, top_k: int = 5) -> str:
        query = f"{request.topic}. Audience: {request.audience}. Objective: {request.business_objective}"
        chunks = self.retriever.retrieve(query, top_k=top_k)
        context = self._format_chunks(chunks)
        template = TEMPLATES[request.content_type].format(
            topic=request.topic,
            audience=request.audience,
            business_objective=request.business_objective,
            tone=request.tone,
        )
        prompt = f"""
{BASE_SYSTEM_PROMPT}

RETRIEVED SOURCE CONTEXT:
{context}

TASK:
{template}

SOURCE-AWARE RULES:
- Use only the retrieved context and cautious general reasoning.
- Include a short source-awareness note for human review.
- Do not invent statistics or regulations.
""".strip()
        return self.llm.generate(prompt).text

    def _format_chunks(self, chunks: List[dict]) -> str:
        lines = []
        for idx, item in enumerate(chunks, 1):
            meta = item.get('metadata', {}) or {}
            lines.append(
                f"[Chunk {idx}]\n"
                f"Source: {meta.get('source_path', 'unknown')}\n"
                f"Type: {meta.get('source_type', 'unknown')}\n"
                f"Heading: {meta.get('heading', 'unknown')}\n"
                f"Text: {item.get('document', item.get('text', ''))}\n"
            )
        return "\n".join(lines)
