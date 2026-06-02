"""
source_validator.py

Human-review helper for controlled source retrieval and approved knowledge-base updates.
"""

from pathlib import Path
from datetime import date


class SourceValidator:
    TRUSTED_DOMAINS = [
        "iea.org", "irena.org", "energy.ec.europa.eu", "digital-strategy.ec.europa.eu",
        "energy.gov", "weforum.org", "acer.europa.eu", "entsoe.eu"
    ]

    def __init__(self, project_root: str):
        self.project_root = Path(project_root)

    def draft_source_note(self, title: str, url: str, summary: str) -> Path:
        status = "trusted_domain" if any(domain in url for domain in self.TRUSTED_DOMAINS) else "needs_review"
        slug = title.lower().replace(' ', '_').replace('/', '_')[:60]
        path = self.project_root / 'knowledge_base' / 'secondary' / 'source_drafts' / f'{slug}.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"""# {title}

- URL: {url}
- Review status: {status}
- Date captured: {date.today().isoformat()}

## Summary

{summary}

## Human review checklist

- [ ] Source is official or reputable.
- [ ] Summary is accurate.
- [ ] Claims are not overstated.
- [ ] Suitable for secondary knowledge base.
""", encoding='utf-8')
        return path
