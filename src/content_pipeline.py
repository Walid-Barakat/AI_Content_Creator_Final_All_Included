from pathlib import Path
from knowledge_base import KnowledgeBase
from llm_integration import LLMClient
from prompt_templates import build_prompt, build_brief_prompt, ContentRequest
from quality_checker import QualityChecker


class ContentPipeline:
    def __init__(self, project_root: str, demo_mode: bool = False):
        self.project_root = Path(project_root)
        self.kb = KnowledgeBase(project_root)
        self.llm = LLMClient(demo_mode=demo_mode)
        self.q = QualityChecker()

    def document(self):
        self.kb.load()
        return self.kb.summary()

    def monitor(self, request):
        return (
            f"# Content Need Summary\n\n"
            f"Topic: {request.topic}\n\n"
            f"Audience: {request.audience}\n\n"
            f"Objective: {request.business_objective}\n\n"
            f"Risk note: avoid unsupported statistics and generic AI claims."
        )

    def brief(self, request):
        self.kb.load()
        return self.llm.generate(build_brief_prompt(request, self.kb.build_context())).text

    def publish(self, request):
        self.kb.load()
        return self.llm.generate(build_prompt(request, self.kb.build_context())).text

    def iterate(self, content, audience=''):
        return self.q.evaluate(content, audience).to_markdown()

    def save_output(self, folder, filename, content):
        p = self.project_root / 'outputs' / folder / filename
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content.strip() + '\n', encoding='utf-8')
        return p
