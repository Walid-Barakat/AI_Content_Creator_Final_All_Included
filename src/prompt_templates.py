from dataclasses import dataclass
from typing import Dict


@dataclass
class ContentRequest:
    content_type: str
    topic: str
    audience: str
    business_objective: str
    tone: str = 'strategic, expert, practical, clear, and credible'


BASE_SYSTEM_PROMPT = (
    "You are the i@work Energy AI Content Studio. Act as a senior energy transition, "
    "power-sector planning, and AI infrastructure energy strategy consultant. Use supplied "
    "company and industry context. Do not invent statistics, regulations, client references, "
    "or source claims. Avoid generic AI hype. Use specific energy-sector language when relevant."
)

TEMPLATES: Dict[str, str] = {
    'linkedin': 'Create a LinkedIn thought-leadership post about {topic} for {audience}. Business objective: {business_objective}. Include a hook, three strategic insights, practical implication, and soft closing.',
    'website': 'Create a website service section about {topic} for {audience}. Business objective: {business_objective}. Include headline, problem, how i@work helps, components, value, and call to action.',
    'outreach_email': 'Create a concise client outreach email about {topic} for {audience}. Business objective: {business_objective}. Include subject, opening, challenge, value proposition, next step, and closing.',
    'executive_brief': 'Create a one-page executive brief about {topic} for {audience}. Business objective: {business_objective}. Include context, why it matters, risks, opportunities, recommended action, and i@work relevance.',
    'market_note': 'Create a market insight note about {topic} for {audience}. Business objective: {business_objective}. Include market signal, interpretation, client implications, practical response, and i@work perspective.',
}


def build_prompt(request: ContentRequest, context: str) -> str:
    template = TEMPLATES[request.content_type].format(
        topic=request.topic,
        audience=request.audience,
        business_objective=request.business_objective,
    )
    return (
        f"{BASE_SYSTEM_PROMPT}\n\n"
        f"KNOWLEDGE BASE CONTEXT:\n{context}\n\n"
        f"TASK:\n{template}\n\n"
        f"QUALITY RULES:\n"
        f"Make it specific to i@work and the energy sector. "
        f"Avoid unsupported facts and generic AI language."
    )


def build_brief_prompt(request: ContentRequest, context: str) -> str:
    return (
        f"{BASE_SYSTEM_PROMPT}\n\n"
        f"KNOWLEDGE BASE CONTEXT:\n{context}\n\n"
        f"Create a structured content brief for content type {request.content_type}, "
        f"topic {request.topic}, audience {request.audience}, objective {request.business_objective}. "
        f"Include purpose, audience needs, key messages, company positioning, industry context, "
        f"claims to avoid, structure, and human review checklist."
    )
