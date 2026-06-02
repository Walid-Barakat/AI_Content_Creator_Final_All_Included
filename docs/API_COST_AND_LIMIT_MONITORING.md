# API Cost, Tier, and Limit Monitoring

## Purpose

This file documents how the project monitors AI API usage, cost exposure, usage tier, spend limits, and rate-limit risks when using OpenAI, Codex, Claude, or Claude Code.

## Why monitoring is needed

LLM providers usually apply token-based pricing, usage tiers, spend limits, and rate limits. The project therefore uses demo mode, short test prompts, saved outputs, and manual review to avoid unnecessary API calls.

## Providers and tools

| Provider or tool | Used for | Cost or limit consideration | Control method |
|---|---|---|---|
| OpenAI API | LLM generation for briefs and final content | Token-based pricing and API rate limits | Use `.env`, short prompts, demo mode, and limited test calls |
| OpenAI Codex | Coding assistance and refactoring | Plan-based or usage-based limits depending on access | Use only for targeted code tasks |
| Anthropic Claude API | Optional alternative LLM or review assistant | Token pricing, usage tiers, spend limits, and rate limits | Use for selected comparison or review tasks |
| Claude Code | Optional coding-agent workflow | May be subscription-based or token-metered depending on setup | Use short sessions and manual review |

## Practical monitoring checklist

Before running API calls:

- [ ] Is demo mode enough for this test?
- [ ] Is the prompt short and focused?
- [ ] Is unnecessary markdown context removed?
- [ ] Is the API key stored only in `.env`?
- [ ] Is `.env` included in `.gitignore`?
- [ ] Have previous outputs already been saved?
- [ ] Is the provider dashboard checked for usage and limits?

After running API calls:

- [ ] Save generated output under `outputs/`.
- [ ] Record meaningful AI-assisted changes in the prompt tracking log.
- [ ] Check whether the output requires another API call or only manual editing.
- [ ] If rate limits appear, reduce prompt size or delay further testing.
- [ ] If cost risk appears, switch to demo mode.

## Cost-control design decisions

1. The project includes `--demo` mode to test the full workflow without paid API calls.
2. The system saves outputs locally to avoid repeated generation.
3. Markdown context is limited before prompt assembly.
4. Full RAG and vector retrieval are future features, not MVP requirements.
5. Human review is required before accepting AI-generated code or content.
6. Long autonomous coding-agent sessions are avoided.
7. Provider dashboards are checked during development when paid or limited API calls are used.

## Provider-specific notes

### OpenAI API and Codex

OpenAI API usage should be monitored through provider dashboards and rate-limit documentation. API calls are limited to controlled content-generation tests, while demo mode is used for development and presentation rehearsals.

Codex is used as a coding assistant for targeted tasks such as generating Python modules, debugging, and refactoring. It is not used as an uncontrolled autonomous agent.

### Anthropic Claude and Claude Code

Claude is used as an optional review and alternative reasoning assistant. Claude API usage is monitored because Anthropic applies usage tiers, spend limits, and rate limits. Claude Code may also involve usage limits depending on the plan or setup, so the project uses short sessions and manual review.

### Cost and security policy

No API keys are hardcoded. All keys are stored in `.env`, and `.env` is excluded from GitHub using `.gitignore`.
