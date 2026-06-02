# AI Tools, Prompt Tracking, and API Governance

## Purpose

This document governs the use of ChatGPT, Codex, Claude, and Claude Code in the AI Content Creator project.

The goal is to show meaningful AI-assisted development while preserving human control, traceability, cost awareness, and security.

## AI tools used

| Tool | Project role | Allowed use | Human review |
|---|---|---|---|
| ChatGPT | Project analysis, requirements mapping, documentation, prompt strategy, evaluation mapping | Planning, writing, architecture guidance | Required |
| Codex | Coding assistant for Python modules, refactoring, debugging | Targeted code edits only | Required |
| Claude | Alternative reasoning, review, documentation improvement, prompt quality review | Review and second-opinion reasoning | Required |
| Claude Code | Optional coding-agent support for codebase navigation and implementation | Controlled coding sessions | Required |

## Prompt tracking table

| ID | Tool | Prompt purpose | Files affected | Result | Human review | Cost/limit note |
|---|---|---|---|---|---|---|
| PT-001 | ChatGPT | Map project requirements to MVP and full achievement scope | `PROJECT_REQUIREMENTS.md`, docs | Execution map created | Accepted after editing | No project API call |
| PT-002 | Codex | Refactor markdown processor and pipeline code | `src/document_processor.py`, `src/content_pipeline.py` | Cleaner code and comments | Tested manually | Targeted session only |
| PT-003 | Claude | Review prompt templates for generic AI wording | `templates/`, `src/prompt_templates.py` | Stronger anti-generic rules | Accepted selectively | Review-only use |
| PT-004 | Claude Code | Inspect Streamlit app and suggest evaluation evidence improvements | `app.py`, docs | Suggested page and evidence changes | Human confirmed | Short session |
| PT-005 | ChatGPT | Design content integrity and originality checker | `src/content_integrity_checker.py` | New integrity module | Reviewed and edited | No project API call |
| PT-006 | Codex | Add security guardrail functions | `src/security_exchange_guardrails.py` | Sensitive-data warning logic | Tested manually | Targeted coding |
| PT-007 | ChatGPT | Design RAG roadmap and stretch requirements | RAG docs | RAG roadmap created | Accepted | No project API call |
| PT-008 | Claude | Review final project narrative and limitations | README, docs | Improved MVP vs stretch wording | Accepted selectively | Review-only use |

## API cost, tier, and rate-limit governance

| Provider | Risk | Control |
|---|---|---|
| OpenAI API | token costs, usage limits, rate limits | demo mode, short prompts, output saving, dashboard check |
| Anthropic API | token costs, spend limits, rate limits | provider dashboard check, short tests, selected real calls only |
| Codex | plan or usage limits depending on setup | use for targeted coding tasks |
| Claude Code | plan, usage, or workspace limits depending on setup | short sessions, human approval before file changes |

## Cost-control decisions

1. Use demo mode before real API calls.
2. Save all generated outputs under `outputs/`.
3. Avoid repeated full-pipeline generation.
4. Keep prompt context concise.
5. Use RAG retrieval later to reduce irrelevant context.
6. Log meaningful real API calls in `docs/API_USAGE_LOG.md`.
7. Check provider dashboard or plan settings before final demo.
8. Never put API keys in source code.
