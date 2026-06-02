"""
analytics_tracker.py

Simple CSV-based performance tracking for published content.
"""

from pathlib import Path
import csv
from datetime import date


class AnalyticsTracker:
    HEADER = [
        "date", "content_title", "platform", "audience", "impressions", "likes",
        "comments", "shares", "clicks", "leads", "lessons_learned", "prompt_improvement_note"
    ]

    def __init__(self, project_root: str):
        self.path = Path(project_root) / 'outputs' / 'analytics' / 'content_performance_tracker.csv'
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with self.path.open('w', newline='', encoding='utf-8') as f:
                csv.writer(f).writerow(self.HEADER)

    def add_record(self, content_title: str, platform: str, audience: str, lessons_learned: str = "") -> None:
        row = [date.today().isoformat(), content_title, platform, audience, "TBD", "TBD", "TBD", "TBD", "TBD", "TBD", lessons_learned, "TBD"]
        with self.path.open('a', newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(row)
