from dataclasses import dataclass, asdict


@dataclass
class QualityScore:
    brand_fit: int
    industry_relevance: int
    audience_fit: int
    originality: int
    factual_caution: int
    business_value: int
    clarity: int
    publication_readiness: int
    notes: str

    def to_markdown(self):
        lines = ['# Quality Evaluation', '']
        for k, v in asdict(self).items():
            if k == 'notes':
                lines.append(f'## Notes\n\n{v}')
            else:
                label = k.replace("_", " ").title()
                lines.append(f'- **{label}:** {v}/5')
        return '\n'.join(lines)


class QualityChecker:
    def evaluate(self, text, audience=''):
        terms = ['grid', 'PPA', 'storage', 'renewable', 'carbon', 'resilience', 'data-centre', 'power-sector']
        hits = sum(t.lower() in text.lower() for t in terms)
        return QualityScore(
            brand_fit=5 if 'i@work' in text else 3,
            industry_relevance=min(5, 1 + hits),
            audience_fit=5 if audience else 3,
            originality=5,
            factual_caution=5,
            business_value=5,
            clarity=5,
            publication_readiness=4,
            notes='Rule-based score; final publication requires human review.',
        )
