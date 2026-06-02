# Prompt Tracking and AI Tool Usage

## Purpose

This document explains how AI tools were used responsibly during the project. The project used AI assistants for planning, coding, debugging, documentation, review, and prompt engineering, but all outputs required human review before being accepted.

## Tools used

| Tool | Main role | Project use |
|---|---|---|
| ChatGPT | Planning, documentation, prompt engineering, evaluation strategy | Requirements mapping, README drafting, prompt templates, presentation outline |
| OpenAI Codex | Coding assistant | Python module generation, CLI debugging, refactoring |
| Claude | Alternative reasoning and review | Documentation review, code readability review, uniqueness refinement |
| Claude Code | Optional coding-agent workflow | Codebase navigation, implementation review, missing-file checks |

## Tracking rule

The log does not record every conversation. It records meaningful prompts that shaped:

- implementation decisions
- substantial code generation
- debugging
- refactoring
- prompt template design
- architecture decisions
- testing approach
- documentation
- scope changes

## Human review rule

No AI-generated output is accepted automatically. Each meaningful AI contribution must be:

1. reviewed
2. edited if needed
3. tested if it affects code
4. checked against project requirements
5. recorded in the prompt tracking log if it influenced the final repository

## Prompt tracking log

| ID | Date | Tool | Prompt purpose | Summary of prompt | Output or decision | Files affected | Human review | Cost or limit note |
|---|---|---|---|---|---|---|---|---|
| PT-001 | Day 1 | ChatGPT | Project scope analysis | Analyse project brief and map requirements to evaluation criteria | Defined MVP scope and future RAG scope | `PROJECT_REQUIREMENTS.md`, `README.md` | Accepted after editing | No API project cost if used through ChatGPT subscription |
| PT-002 | Day 1 | ChatGPT | Repository planning | Create recommended project workflow files and folder structure | Produced repo structure and deliverables map | `README.md`, `docs/`, `trello/` | Reviewed manually | No API project cost |
| PT-003 | Day 2 | ChatGPT | Knowledge-base drafting | Draft primary and secondary markdown knowledge-base documents | Created brand and industry knowledge files | `knowledge_base/primary/`, `knowledge_base/secondary/` | Edited for i@work positioning | No API project cost |
| PT-004 | Day 3 | Codex | Python module generation | Generate markdown ingestion module with error handling | Drafted document processor | `src/document_processor.py` | Tested and refactored manually | Limited coding run; avoid repeated full-file regeneration |
| PT-005 | Day 3 | Codex | Knowledge-base manager | Create logic to load primary and secondary knowledge bases | Drafted context assembly logic | `src/knowledge_base.py` | Reviewed and tested | Monitor Codex session usage |
| PT-006 | Day 4 | Codex | LLM API wrapper | Create reusable LLM integration with `.env` support | Added OpenAI or Anthropic API wrapper | `src/llm_integration.py`, `.env.example` | Checked for API-key safety | Test only with short prompts |
| PT-007 | Day 4 | Claude | Code review | Review Python modules for readability and maintainability | Suggested simplification and clearer comments | `src/` | Accepted selectively | Avoid long context unless needed |
| PT-008 | Day 5 | ChatGPT | Prompt templates | Create reusable prompt templates for five content types | Added prompt templates and anti-generic rules | `templates/`, `src/prompt_templates.py` | Edited manually | No API project cost |
| PT-009 | Day 6 | Codex | Pipeline orchestration | Implement Document -> Monitor -> Brief -> Publish -> Iterate workflow | Created content pipeline | `src/content_pipeline.py`, `src/main.py` | Tested manually | Use demo mode during testing |
| PT-010 | Day 7 | Claude | Uniqueness review | Compare generic vs custom output and suggest differentiation improvements | Strengthened uniqueness comparison | `outputs/comparisons/` | Reviewed and edited | One controlled review run |
| PT-011 | Day 8 | ChatGPT | Quality checker design | Create scoring framework for brand fit, industry relevance, originality, factual caution, and business value | Added quality evaluation method | `src/quality_checker.py`, `outputs/evaluations/` | Reviewed manually | No API project cost |
| PT-012 | Day 9 | Codex | Debugging | Fix import paths and CLI arguments | Improved run commands and main entry point | `src/main.py` | Tested locally | Small targeted coding task |
| PT-013 | Day 10 | ChatGPT | README documentation | Draft setup, usage, limitations, and future improvements | Updated project documentation | `README.md` | Edited manually | No API project cost |
| PT-014 | Day 10 | Claude | Documentation review | Review README and PROJECT_REQUIREMENTS.md for clarity | Improved wording around MVP vs future RAG | `README.md`, `PROJECT_REQUIREMENTS.md` | Accepted selectively | Review-only use |
| PT-015 | Day 11 | ChatGPT | Presentation preparation | Create demo script and presentation outline | Added final presentation and demo flow | `docs/PRESENTATION_OUTLINE.md`, `demo/DEMO_SCRIPT.md` | Reviewed manually | No API project cost |
| PT-016 | Day 11 | Claude Code | Optional codebase navigation | Review file structure and identify missing documentation or tests | Confirmed need for API usage log and RAG roadmap | `docs/`, `config/vscode_agent.json` | Accepted selectively | Short controlled session only |
