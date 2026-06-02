"""
chunker.py

Future RAG extension module.
Splits markdown documents into retrievable chunks while preserving metadata.
"""

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict
import re


@dataclass
class TextChunk:
    chunk_id: str
    source_path: str
    source_type: str
    heading: str
    text: str
    word_count: int

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)


class MarkdownChunker:
    def __init__(self, chunk_words: int = 220, overlap_words: int = 40):
        self.chunk_words = chunk_words
        self.overlap_words = overlap_words

    def chunk_document(self, source_path: str, source_type: str, content: str) -> List[TextChunk]:
        sections = self._split_by_headings(content)
        chunks: List[TextChunk] = []
        counter = 1
        for heading, section_text in sections:
            words = section_text.split()
            if not words:
                continue
            step = max(1, self.chunk_words - self.overlap_words)
            for start in range(0, len(words), step):
                part = words[start:start + self.chunk_words]
                if len(part) < 25 and chunks:
                    break
                text = " ".join(part).strip()
                chunk_id = f"{Path(source_path).stem}-{counter:04d}"
                chunks.append(TextChunk(
                    chunk_id=chunk_id,
                    source_path=source_path,
                    source_type=source_type,
                    heading=heading,
                    text=text,
                    word_count=len(part),
                ))
                counter += 1
        return chunks

    def _split_by_headings(self, content: str):
        current_heading = "Document"
        current_lines = []
        sections = []
        for line in content.splitlines():
            if re.match(r"^#{1,6}\s+", line.strip()):
                if current_lines:
                    sections.append((current_heading, "\n".join(current_lines).strip()))
                current_heading = line.strip().lstrip('#').strip()
                current_lines = [line]
            else:
                current_lines.append(line)
        if current_lines:
            sections.append((current_heading, "\n".join(current_lines).strip()))
        return sections
