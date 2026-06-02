"""
content_calendar.py

Generates a simple consulting content calendar.
"""

from pathlib import Path
from datetime import date


class ContentCalendar:
    DEFAULT_THEMES = [
        ("Week 1", "AI infrastructure energy strategy", "LinkedIn post", "Data-centre developers", "Thought leadership"),
        ("Week 2", "Grid connection risk", "Executive brief", "Investors and public sector", "Market education"),
        ("Week 3", "VPPs and flexibility", "Market note", "Utilities and clean-tech firms", "Positioning"),
        ("Week 4", "Clean power procurement and PPAs", "Outreach email", "Data-centre operators", "Business development"),
    ]

    def __init__(self, project_root: str):
        self.project_root = Path(project_root)

    def generate_monthly_calendar(self, month_label: str = None) -> Path:
        month_label = month_label or date.today().strftime('%B %Y')
        lines = [f"# Content Calendar: {month_label}", "", "| Week | Topic | Content type | Audience | Objective | Status |", "|---|---|---|---|---|---|"]
        for week, topic, ctype, audience, objective in self.DEFAULT_THEMES:
            lines.append(f"| {week} | {topic} | {ctype} | {audience} | {objective} | Planned |")
        path = self.project_root / 'outputs' / 'calendar' / 'monthly_content_calendar.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines)+"\n", encoding='utf-8')
        return path
