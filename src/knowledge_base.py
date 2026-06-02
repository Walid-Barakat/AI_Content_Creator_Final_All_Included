from pathlib import Path
from typing import List, Dict
from document_processor import DocumentProcessor, MarkdownDocument


class KnowledgeBase:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.processor = DocumentProcessor(str(self.project_root))
        self.primary_docs: List[MarkdownDocument] = []
        self.secondary_docs: List[MarkdownDocument] = []

    def load(self) -> None:
        self.primary_docs = self.processor.load_markdown_files('knowledge_base/primary', 'primary')
        self.secondary_docs = self.processor.load_markdown_files('knowledge_base/secondary', 'secondary')

    def summary(self) -> Dict[str, int]:
        return {
            'primary_documents': len(self.primary_docs),
            'secondary_documents': len(self.secondary_docs),
            'total_documents': len(self.primary_docs) + len(self.secondary_docs),
        }

    def build_context(self, max_chars_per_layer: int = 5000) -> str:
        return (
            f"COMPANY CONTEXT - PRIMARY KNOWLEDGE BASE\n"
            f"{self._combine(self.primary_docs, max_chars_per_layer)}\n\n"
            f"INDUSTRY CONTEXT - SECONDARY RESEARCH LAYER\n"
            f"{self._combine(self.secondary_docs, max_chars_per_layer)}"
        )

    def _combine(self, docs, max_chars):
        out = []
        n = 0
        for d in docs:
            chunk = f"\n\n## Source: {d.title}\nPath: {d.path}\n\n{d.content}"
            if n + len(chunk) > max_chars:
                break
            out.append(chunk)
            n += len(chunk)
        return '\n'.join(out).strip()
