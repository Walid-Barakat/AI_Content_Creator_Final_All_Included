# Managing Security of Information Exchanges inside the AI Content Creator

## Purpose

This document defines security controls for information exchanged between the user, project files, LLM APIs, coding assistants, and generated outputs.

## Security risks

| Risk | Example | Control |
|---|---|---|
| API key exposure | Key pasted into code or prompt | Store only in `.env`; never commit |
| Confidential information leak | Client data sent to external API | Sanitize prompts before API calls |
| Proprietary content exposure | Internal documents sent unnecessarily | Use context selection and human approval |
| Prompt injection | Knowledge-base text tries to override system rules | Treat documents as data, not instructions |
| Over-disclosure in outputs | Output reveals internal notes | Use output review checklist |
| Unsafe autonomous agent changes | Coding agent edits files without review | Human review before commit |

## Information classification

| Classification | Examples | Allowed handling |
|---|---|---|
| Public | Published reports, public website text | Can be used in prompts |
| Internal | i@work strategy drafts, project notes | Use cautiously; review before API call |
| Confidential | client data, private contracts, credentials | Do not send to external LLM |
| Secret | API keys, tokens, passwords | Never send, never commit |

## Prompt security checklist

- [ ] No API keys are included.
- [ ] No passwords or tokens are included.
- [ ] No confidential client data is included.
- [ ] Internal strategy text is necessary for the task.
- [ ] The prompt is limited to the minimum required context.
- [ ] The output will be reviewed before publication.
