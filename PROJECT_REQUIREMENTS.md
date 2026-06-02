# PROJECT_REQUIREMENTS.md

## Project name

ACFT0520 Project 2: i@work Energy AI Content Studio

## Project purpose

This project builds an AI Content Creator system for i@work, focused on Energy AI Transformation and AI Infrastructure Energy Strategy.

The system uses company-specific and industry-specific markdown documents to create differentiated, brand-aligned, and evidence-aware content. It follows the required workflow:

**Document -> Monitor -> Brief -> Publish -> Iterate**

The project also documents meaningful AI assistant use through ChatGPT, Codex, Claude, and Claude Code, with human review and API cost, tier, and usage-limit monitoring.

## MVP scope

The MVP includes:

1. Markdown ingestion from the primary company knowledge base.
2. Markdown ingestion from the secondary industry research layer.
3. LLM API integration through a reusable Python module.
4. Five reusable prompt templates.
5. Structured content brief generation.
6. Publication-ready content generation.
7. Generic vs custom content comparison.
8. Quality scoring and human review checklist.
9. VS Code agent configuration.
10. Trello Kanban workflow evidence.
11. Prompt tracking log.
12. API usage, cost, tier, and limit monitoring.
13. RAG development roadmap as future scope.
14. Change log.

## Out of scope for MVP

| Feature | Reason for exclusion | Future implementation |
|---|---|---|
| Full RAG pipeline | Optional stretch feature beyond MVP | Add chunking, embeddings, vector retrieval, and source ranking |
| Embeddings | Not required for markdown-context MVP | Use OpenAI embeddings, sentence-transformers, Chroma, or FAISS |
| Vector database | Not required for small markdown knowledge base | Add ChromaDB or FAISS if the document base grows |
| Automated web monitoring | Adds source-quality and freshness complexity | Add controlled source retrieval with human review |
| Automated social-media publishing | Requires platform APIs and approval controls | Add publishing only after review workflow exists |
| Streamlit interface | Useful but not required for CLI MVP | Add `app.py` as a future interface |
| Content calendar | Business enhancement, not core technical requirement | Add calendar generation after core pipeline works |
| Reviewer approval workflow | Current MVP uses a checklist only | Add Draft -> Review -> Approved -> Published status flow |
| Analytics tracking | Requires published content performance data | Add metrics tracking after content is actually used |

## Functional requirements

| ID | Requirement | Trello card |
|---|---|---|
| FR-001 | The system shall load markdown documents from the primary company knowledge base. | FR-001: Primary KB loader |
| FR-002 | The system shall load markdown documents from the secondary industry research layer. | FR-002: Secondary KB loader |
| FR-003 | The system shall combine selected knowledge-base context into structured prompts. | FR-003: Context assembly |
| FR-004 | The system shall connect to an LLM API using a reusable integration module. | FR-004: LLM integration |
| FR-005 | The system shall generate a structured content brief before final content. | FR-005: Brief generator |
| FR-006 | The system shall generate final publish-ready content for at least five content types. | FR-006: Content outputs |
| FR-007 | The system shall include reusable prompt templates. | FR-007: Prompt templates |
| FR-008 | The system shall compare custom output with generic ChatGPT-style output. | FR-008: Uniqueness comparison |
| FR-009 | The system shall include a quality checker. | FR-009: Quality checker |
| FR-010 | The project shall include Trello Kanban evidence with WIP rules, Definition of Done, and screenshots. | FR-010: Kanban evidence |
| FR-011 | The project shall maintain prompt tracking for meaningful AI coding-agent use. | FR-011: Prompt tracking |
| FR-012 | The project shall maintain a change log for scope or requirement changes. | FR-012: Change log |
| FR-013 | The project shall monitor API cost, tier, usage limits, rate limits, and cost-control decisions. | FR-013: API monitoring |
| FR-014 | The project shall document a future RAG development roadmap beyond the MVP. | FR-014: RAG roadmap |

## Acceptance criteria

### FR-001: Primary knowledge-base loading

- The system reads all `.md` files inside `knowledge_base/primary/`.
- The system returns document titles, source type, and content snippets.
- The system handles missing files or folders gracefully.

### FR-002: Secondary knowledge-base loading

- The system reads all `.md` files inside `knowledge_base/secondary/`.
- The system labels these files as secondary research.
- The system makes the content available for prompt construction.

### FR-003: Context assembly

- The system combines primary and secondary context.
- The system limits context length to avoid overly long prompts.
- The system clearly identifies company context and industry context.

### FR-004: LLM API integration

- The system loads API keys from environment variables.
- The system supports at least one provider, such as OpenAI or Anthropic.
- The system returns generated text from the model.
- The API key is not hardcoded.
- Missing API keys produce clear guidance.

### FR-005: Brief generation

- The system generates a content brief before final output.
- The brief includes topic, audience, objective, key messages, and constraints.
- The brief is saved under `outputs/briefs/`.

### FR-006: Publish-ready content

- The system generates at least five content formats:
  - LinkedIn post
  - website service section
  - client outreach email
  - executive brief
  - market insight note
- Outputs are saved under `outputs/published/`.

### FR-007: Prompt templates

- Prompt templates are stored under `templates/`.
- Each template includes role, task, audience, business objective, company context, industry context, tone, anti-generic rules, and factual caution.
- Templates are reusable and editable.

### FR-008: Uniqueness comparison

- The project includes one generic baseline output.
- The project includes one custom i@work output.
- The project includes a side-by-side comparison table.
- The comparison explains specificity, brand alignment, industry relevance, audience fit, and business value.

### FR-009: Quality checker

- The system scores outputs using brand fit, industry relevance, audience fit, originality, factual caution, business value, clarity, and publication readiness.
- The evaluation is saved under `outputs/evaluations/`.

### FR-010: Kanban evidence

- The Trello board is named with `ACFT0520`.
- It includes visible WIP limit or Definition of Done.
- It uses granular cards.
- It includes requirement IDs on cards.
- Three full-board screenshots are saved:
  - `p2-kanban-planning.png`
  - `p2-kanban-midpoint.png`
  - `p2-kanban-final.png`

### FR-011: Prompt tracking

- Meaningful prompts that influenced code, architecture, debugging, tests, documentation, or scope decisions are recorded.
- The log includes date, AI tool, prompt purpose, summary, output or decision, files affected, human review, and cost or limit note.
- ChatGPT, Codex, Claude, and Claude Code are explicitly listed as supported AI assistants.

### FR-012: Change log

- Scope decisions are recorded.
- Deferred stretch features are documented.
- Changes include reason and impact.

### FR-013: API cost, tier, and limit monitoring

- API usage is monitored in `docs/API_USAGE_LOG.md`.
- Cost-control policy is documented in `docs/API_COST_AND_LIMIT_MONITORING.md`.
- Demo mode is used before paid API calls where possible.
- Provider dashboards or plan limits are checked during development.
- Outputs are saved locally to avoid unnecessary repeat calls.

### FR-014: RAG roadmap

- Future RAG scope is documented in `docs/RAG_DEVELOPMENT_ROADMAP.md`.
- RAG is clearly separated from MVP scope.
- The roadmap includes markdown retrieval, chunking, embeddings, vector database, semantic retrieval, source-aware generation, retrieval logs, and human-approved source updates.

## AI coding-agent rules

1. Do not hardcode API keys.
2. Do not commit `.env`.
3. Use demo mode before paid API calls where possible.
4. Keep prompts short and focused during API testing.
5. Save outputs locally to avoid repeated generation.
6. Track meaningful AI-assisted work in the prompt log.
7. Update the API usage log after meaningful paid or limited usage.
8. Use Codex for targeted coding tasks only.
9. Use Claude or Claude Code for review, debugging, and alternative reasoning when helpful.
10. Do not run autonomous coding agents continuously without human review.
11. Review all AI-generated code before committing.
12. Prioritize MVP requirements before stretch features.
13. Do not add full RAG, embeddings, or vector databases until the MVP is complete.

## AI tools used

| Tool | Role in project | Usage type | Human review required |
|---|---|---|---|
| ChatGPT | Project analysis, requirements mapping, documentation, prompt templates, evaluation strategy | Planning and documentation | Yes |
| OpenAI Codex | Python code generation, refactoring, debugging, file-structure support | Coding assistant | Yes |
| Claude | Alternative reasoning, documentation review, prompt refinement, code review | Review and improvement | Yes |
| Claude Code | Optional coding-agent support for codebase navigation, implementation, and debugging | Coding agent | Yes |

## Cost, tier, and limit monitoring

| Provider or tool | Cost model or limit type | Project control action |
|---|---|---|
| OpenAI API | Token-based API pricing and API rate limits | Use short prompts, demo mode, `.env`, limited test runs, and output saving |
| OpenAI Codex | Plan-based or usage-based coding support depending on access route | Use for targeted coding tasks only, not continuous autonomous runs |
| Anthropic Claude API | Token-based pricing, spend tiers, and rate limits | Use only for comparison, review, or fallback generation |
| Claude Code | Usage may depend on subscription or API-token consumption depending on setup | Use short sessions, avoid unnecessary repeated runs, review generated changes manually |

## Cost-control rules

1. Use demo mode before calling paid APIs.
2. Avoid repeated full-pipeline API calls during debugging.
3. Save generated outputs under `outputs/`.
4. Keep prompts focused and avoid sending unnecessary long context.
5. Use markdown context selection before sending prompts to the LLM.
6. Do not run autonomous coding agents continuously.
7. Track meaningful AI-assisted changes in this log.
8. Never commit `.env` or API keys to GitHub.
9. Check provider dashboards for usage, tier, and rate-limit status.
10. If API limits or cost risks appear, switch to demo mode or reduce context length.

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

## Change log

| Date | Change | Reason | Impact |
|---|---|---|---|
| Day 1 | Full RAG, embeddings, vector database, automated monitoring, social publishing, Streamlit UI, calendar generation, reviewer workflow, and analytics moved to future improvements | These are beyond the required MVP and could distract from core evaluation criteria | MVP remains focused on markdown ingestion, LLM API integration, prompt templates, uniqueness evidence, and Kanban/specs discipline |
| Day 2 | Added Codex, Claude, and Claude Code to the AI tool-use and prompt tracking policy | The project used multiple AI assistants for coding, review, documentation, and prompt refinement | Improved transparency, human review discipline, and evaluation evidence |
| Day 2 | Added API cost, tier, and limit monitoring | LLM providers use token pricing, usage tiers, spend limits, and rate limits | Reduced cost risk and improved responsible AI workflow |
| Day 3 | Added RAG development roadmap | RAG is important for future AI consulting and integration scope but not required for MVP | Shows advanced development path without overengineering the MVP |

## Human review checklist

Before marking an output as ready:

- [ ] Does the content match i@work positioning?
- [ ] Is the audience clear?
- [ ] Is the energy-sector terminology accurate?
- [ ] Does the content avoid generic AI hype?
- [ ] Are factual claims cautious?
- [ ] Is the business objective visible?
- [ ] Is the output ready for light publication editing?
- [ ] Has the output been scored?
- [ ] Has the final file been saved under `outputs/`?
- [ ] Was any meaningful AI assistance recorded in the prompt log?
- [ ] Was any API use recorded in the API usage log?

## Definition of Done

A card is done only when:

- The requirement is implemented.
- Acceptance criteria are checked.
- Relevant files are committed to GitHub.
- Output, screenshot, or demo evidence is created.
- `PROJECT_REQUIREMENTS.md` is updated if scope or requirements changed.
- Prompt tracking is updated if AI assistance shaped the work.
- API usage is logged when paid or limited provider calls were used.

## Meeting-Derived Requirements Integration

The project also incorporates requirements extracted from meeting and discussion notes dated 2026-05-19, 2026-05-21, 2026-05-23, 2026-05-26, and 2026-05-28.

The full mapping is stored in:

- `docs/MEETING_REQUIREMENTS_TRACEABILITY.md`
- `docs/MEETING_REQUIREMENTS_MASTER_REGISTER.csv`

### Key meeting-derived requirements now covered

- Do not build a chatbot. The project is scoped as a content/report-generation system.
- Define project inputs and outputs before implementation.
- Use markdown specs to guide Codex and other AI agents.
- Use a separate environment and document setup instructions.
- Keep prompts separate from code where possible.
- Never hardcode API keys or commit `.env`.
- Track ChatGPT, Codex, Claude, and Claude Code usage in the prompt log.
- Monitor API cost, tier, usage limits, and rate-limit risks.
- Use Trello/Kanban with WIP limit, Definition of Done, and three screenshots.
- Show that the custom system output is different from generic ChatGPT output.
- Iterate prompts until output is specific, polished, and non-generic.
- Use structured quality or differentiation metrics.
- Prepare a concise elevator pitch and full project walkthrough.
- Treat full RAG, embeddings, and vector databases as optional stretch scope beyond the MVP.

### Remaining external evidence actions

These items are not missing design requirements; they require final external evidence before submission:

1. Create and screenshot the actual Trello board.
2. Push the project to GitHub with meaningful commits.
3. Create the final PPTX presentation deck.
4. Confirm presentation schedule and deadline on Slack.
5. Update the API usage log after real API calls.

