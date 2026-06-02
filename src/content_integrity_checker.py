"""
content_integrity_checker.py

Internal review layer for content integrity, originality, writing quality,
similarity risk, and copyright caution.

This module does not replace Turnitin, Grammarly, legal review, or institutional
plagiarism systems. It provides a project-level risk review for human approval.
"""

from dataclasses import dataclass
from difflib import SequenceMatcher
from typing import List


GENERIC_AI_PHRASES = [
    "ai is transforming everything",
    "unlock the power",
    "game changer",
    "the future is now",
    "revolutionary",
    "cutting-edge solution",
]

ENERGY_TERMS = [
    "grid connection",
    "ppa",
    "storage",
    "carbon accounting",
    "resilience",
    "power-sector planning",
    "renewable",
    "flexibility",
    "vpp",
    "data centre",
    "data center",
]

BRAND_TERMS = [
    "i@work",
    "energy ai transformation",
    "ai infrastructure energy strategy",
]


@dataclass
class IntegrityReport:
    similarity_risk: str
    originality_score: int
    writing_quality_score: int
    generic_ai_language_found: List[str]
    copyright_caution: str
    source_attribution_note: str
    human_review_required: bool
    recommendations: List[str]

    def to_markdown(self) -> str:
        lines = ["# Content Integrity, Originality, Writing Quality, and Copyright Risk Report", ""]
        lines.append(f"- **Similarity risk:** {self.similarity_risk}")
        lines.append(f"- **Originality score:** {self.originality_score}/5")
        lines.append(f"- **Writing quality score:** {self.writing_quality_score}/5")
        lines.append(f"- **Copyright caution:** {self.copyright_caution}")
        lines.append(f"- **Source attribution note:** {self.source_attribution_note}")
        lines.append(f"- **Human review required:** {'Yes' if self.human_review_required else 'No'}")
        lines.append("")
        lines.append("## Generic AI language found")
        if self.generic_ai_language_found:
            for phrase in self.generic_ai_language_found:
                lines.append(f"- {phrase}")
        else:
            lines.append("- None detected")
        lines.append("")
        lines.append("## Recommendations")
        for rec in self.recommendations:
            lines.append(f"- {rec}")
        return "\n".join(lines)


class ContentIntegrityChecker:
    def check(self, generated_text: str, source_texts: List[str] = None) -> IntegrityReport:
        source_texts = source_texts or []
        lower = generated_text.lower()

        generic_found = [p for p in GENERIC_AI_PHRASES if p in lower]
        energy_hits = sum(1 for term in ENERGY_TERMS if term in lower)
        brand_hits = sum(1 for term in BRAND_TERMS if term in lower)

        max_similarity = self._max_similarity(generated_text, source_texts)
        if max_similarity >= 0.75:
            similarity_risk = "High"
        elif max_similarity >= 0.45:
            similarity_risk = "Medium"
        else:
            similarity_risk = "Low"

        originality_score = 5
        if generic_found:
            originality_score -= 2
        if brand_hits == 0:
            originality_score -= 1
        if energy_hits < 3:
            originality_score -= 1
        originality_score = max(1, originality_score)

        recommendations = []
        if generic_found:
            recommendations.append("Replace generic AI phrases with energy-sector-specific consulting language.")
        if brand_hits == 0:
            recommendations.append("Add i@work positioning or service logic.")
        if energy_hits < 3:
            recommendations.append("Add more energy-sector terminology such as grid connection, PPAs, storage, carbon accounting, or resilience.")
        if similarity_risk != "Low":
            recommendations.append("Review similar passages and rewrite wording or add source attribution.")
        recommendations.append("Complete human review before publication.")

        return IntegrityReport(
            similarity_risk=similarity_risk,
            originality_score=originality_score,
            writing_quality_score=self._writing_quality_score(generated_text),
            generic_ai_language_found=generic_found,
            copyright_caution="This is a cautionary review only. It does not provide legal clearance.",
            source_attribution_note="Add source notes for factual, market, regulatory, or statistical claims.",
            human_review_required=True,
            recommendations=recommendations,
        )

    def _max_similarity(self, generated_text: str, source_texts: List[str]) -> float:
        if not source_texts:
            return 0.0
        generated = " ".join(generated_text.lower().split())
        scores = []
        for src in source_texts:
            src_clean = " ".join(src.lower().split())
            if src_clean:
                scores.append(SequenceMatcher(None, generated[:4000], src_clean[:4000]).ratio())
        return max(scores) if scores else 0.0

    def _writing_quality_score(self, text: str) -> int:
        words = text.split()
        if not words:
            return 1
        sentence_count = max(1, text.count(".") + text.count("!") + text.count("?"))
        avg_sentence_len = len(words) / sentence_count
        score = 5
        if avg_sentence_len > 32:
            score -= 1
        if len(words) < 80:
            score -= 1
        unique_ratio = len(set(w.lower().strip(".,;:!?") for w in words)) / len(words)
        if unique_ratio < 0.45:
            score -= 1
        return max(1, score)
