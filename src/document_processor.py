from dataclasses import dataclass
from pathlib import Path
from typing import List
import re

@dataclass
class MarkdownDocument:
    title: str
    path: str
    source_type: str
    content: str
    headings: List[str]
    word_count: int
    def snippet(self, length:int=250)->str:
        clean=' '.join(self.content.split())
        return clean[:length]+('...' if len(clean)>length else '')

class DocumentProcessor:
    def __init__(self, base_path:str):
        self.base_path=Path(base_path)
    def load_markdown_files(self, folder:str, source_type:str)->List[MarkdownDocument]:
        folder_path=self.base_path/folder
        if not folder_path.exists():
            print(f'[warning] Folder not found: {folder_path}')
            return []
        docs=[]
        for file_path in sorted(folder_path.rglob('*.md')):
            content=file_path.read_text(encoding='utf-8')
            if not content.strip():
                continue
            title=self._extract_title(content,file_path)
            headings=[l.strip() for l in content.splitlines() if l.strip().startswith('#')]
            wc=len(re.findall(r'\w+',content))
            docs.append(MarkdownDocument(title,str(file_path),source_type,content,headings,wc))
        return docs
    def _extract_title(self, content:str, file_path:Path)->str:
        for line in content.splitlines():
            if line.strip().startswith('# '): return line.replace('#','',1).strip()
        return file_path.stem.replace('_',' ').title()
