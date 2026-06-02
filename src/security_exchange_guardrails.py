"""
security_exchange_guardrails.py

Security checks for information exchange inside the AI Content Creator.
"""

from dataclasses import dataclass
from typing import List
import re


SECRET_PATTERNS = [
    r"sk-[A-Za-z0-9_\-]{20,}",
    r"ANTHROPIC_API_KEY\s*=",
    r"OPENAI_API_KEY\s*=",
    r"api[_-]?key",
    r"password\s*=",
    r"token\s*=",
]

CONFIDENTIAL_TERMS = [
    "confidential",
    "nda",
    "non-disclosure",
    "client contract",
    "private financial",
    "personal data",
    "passport",
    "bank account",
    "secret",
]


@dataclass
class SecurityReview:
    risk_level: str
    issues: List[str]
    allowed_for_external_api: bool
    recommendations: List[str]

    def to_markdown(self) -> str:
        lines = ["# Security of Information Exchange Review", ""]
        lines.append(f"- **Risk level:** {self.risk_level}")
        lines.append(f"- **Allowed for external API:** {'Yes' if self.allowed_for_external_api else 'No'}")
        lines.append("")
        lines.append("## Issues")
        if self.issues:
            for issue in self.issues:
                lines.append(f"- {issue}")
        else:
            lines.append("- No obvious security issue detected")
        lines.append("")
        lines.append("## Recommendations")
        for rec in self.recommendations:
            lines.append(f"- {rec}")
        return "\n".join(lines)


class SecurityExchangeGuardrails:
    def review_text(self, text: str) -> SecurityReview:
        issues = []
        lower = text.lower()

        for pattern in SECRET_PATTERNS:
            if re.search(pattern, text, flags=re.IGNORECASE):
                issues.append(f"Potential secret or credential pattern detected: `{pattern}`")

        for term in CONFIDENTIAL_TERMS:
            if term in lower:
                issues.append(f"Potential confidential information term detected: `{term}`")

        if issues:
            risk_level = "High"
            allowed = False
        elif len(text) > 12000:
            risk_level = "Medium"
            allowed = True
            issues.append("Large prompt context detected. Review whether all content is necessary.")
        else:
            risk_level = "Low"
            allowed = True

        recommendations = [
            "Never send API keys, passwords, tokens, or `.env` content to an external AI API.",
            "Remove confidential client information before LLM calls.",
            "Use the minimum required context for prompts.",
            "Review generated outputs before publication.",
            "Record meaningful AI-assisted work in the prompt tracking log.",
        ]

        return SecurityReview(
            risk_level=risk_level,
            issues=issues,
            allowed_for_external_api=allowed,
            recommendations=recommendations,
        )
