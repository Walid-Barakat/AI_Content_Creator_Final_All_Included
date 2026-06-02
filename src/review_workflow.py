"""
review_workflow.py

Human-in-the-loop approval workflow for generated content.
"""

from pathlib import Path
import shutil


class ReviewWorkflow:
    VALID_STATUSES = ["draft", "human_review", "approved", "published", "needs_revision", "rejected"]

    def __init__(self, project_root: str):
        self.project_root = Path(project_root)

    def submit_for_review(self, source_file: str) -> Path:
        src = Path(source_file)
        target = self.project_root / 'outputs' / 'review_queue' / src.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        return target

    def approve(self, review_file: str) -> Path:
        src = Path(review_file)
        target = self.project_root / 'outputs' / 'approved' / src.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        return target

    def reject(self, review_file: str) -> Path:
        src = Path(review_file)
        target = self.project_root / 'outputs' / 'rejected' / src.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        return target
