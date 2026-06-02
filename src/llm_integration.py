import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv


@dataclass
class LLMResponse:
    text: str
    provider: str
    model: str
    demo_mode: bool = False


class LLMClient:
    def __init__(self, provider: Optional[str] = None, model: Optional[str] = None, demo_mode: bool = False):
        load_dotenv()
        self.provider = (provider or os.getenv('LLM_PROVIDER', 'openai')).lower()
        self.model = model or os.getenv('LLM_MODEL', 'gpt-4o-mini')
        self.demo_mode = demo_mode

    def generate(self, prompt: str) -> LLMResponse:
        if self.demo_mode:
            return self._demo_response()
        if self.provider == 'openai':
            return self._openai_generate(prompt)
        if self.provider == 'anthropic':
            return self._anthropic_generate(prompt)
        raise ValueError(f'Unsupported provider: {self.provider}')

    def _openai_generate(self, prompt):
        key = os.getenv('OPENAI_API_KEY')
        if not key:
            raise EnvironmentError('OPENAI_API_KEY is missing. Use .env or --demo.')
        from openai import OpenAI
        c = OpenAI(api_key=key)
        r = c.chat.completions.create(
            model=self.model,
            messages=[{'role': 'user', 'content': prompt}],
            temperature=0.6,
        )
        return LLMResponse(r.choices[0].message.content, 'openai', self.model, False)

    def _anthropic_generate(self, prompt):
        key = os.getenv('ANTHROPIC_API_KEY')
        if not key:
            raise EnvironmentError('ANTHROPIC_API_KEY is missing. Use .env or --demo.')
        import anthropic
        c = anthropic.Anthropic(api_key=key)
        r = c.messages.create(
            model=self.model,
            max_tokens=1200,
            temperature=0.6,
            messages=[{'role': 'user', 'content': prompt}],
        )
        text = '\n'.join([b.text for b in r.content if hasattr(b, 'text')])
        return LLMResponse(text, 'anthropic', self.model, False)

    def _demo_response(self):
        text = (
            "AI infrastructure is no longer only a cloud or computing question. "
            "It is becoming a power-sector planning question. For data-centre developers, "
            "utilities, investors, and public-sector actors, the strategic issue is whether "
            "grid connection, clean electricity procurement, storage, cooling, carbon accounting, "
            "and resilience are planned together. This is where i@work connects Energy AI "
            "Transformation with AI Infrastructure Energy Strategy."
        )
        return LLMResponse(text, self.provider, self.model, True)
