"""
source_retriever.py

Controlled placeholder for future automated source retrieval.
The MVP does not automatically scrape or publish sources.
"""

from source_validator import SourceValidator


class SourceRetriever:
    def __init__(self, project_root: str):
        self.validator = SourceValidator(project_root)

    def create_manual_source_draft(self, title: str, url: str, summary: str):
        """Creates a markdown source note for human approval."""
        return self.validator.draft_source_note(title, url, summary)
