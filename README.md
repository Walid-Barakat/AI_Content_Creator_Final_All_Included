# ACFT0520 Project 2: i@work Energy AI Content Studio

## Project overview

This project builds a Python-based AI Content Creator for i@work, a Bonn-based consultancy positioned around **Energy AI Transformation and AI Infrastructure Energy Strategy**.

The system generates brand-aligned, industry-specific, and publication-ready content by using two markdown knowledge bases:

1. **Primary Knowledge Base:** company-specific documents, including brand guidelines, service positioning, strategic language, and past content examples.
2. **Secondary Research Layer:** industry context, including AI for energy systems, data-centre energy strategy, market trends, competitor positioning, and customer feedback.

The required workflow is:

**Document -> Monitor -> Brief -> Publish -> Iterate**

The project also documents responsible AI tool use. ChatGPT, Codex, Claude, and Claude Code may be used as coding, reasoning, documentation, and review assistants, but all outputs require human review before acceptance.

## Business problem

Generic AI content often sounds similar, vague, and disconnected from real business context. This project solves that problem by combining:

- company-specific brand knowledge
- sector-specific energy knowledge
- reusable prompt templates
- structured content briefs
- human review
- quality scoring
- comparison against generic baseline outputs
- prompt tracking and AI-tool governance
- API cost, tier, usage-limit, and rate-limit monitoring

## Target users

- i@work as an energy and AI infrastructure strategy consultancy
- utilities
- data-centre developers
- clean-tech investors
- public-sector institutions
- renewable energy and storage companies
- EU and MENA energy cooperation actors

## Main content types

The MVP generates five content formats:

1. LinkedIn thought-leadership post
2. Website service section
3. Client outreach email
4. Executive brief
5. Market insight note

## Repository structure

```text
ai-content-creator/
├── src/
├── knowledge_base/
├── templates/
├── outputs/
├── config/
├── docs/
├── trello/
├── demo/
├── vector_db/
├── PROJECT_REQUIREMENTS.md
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup instructions

### 1. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your environment file

```bash
cp .env.example .env
```

Then add your API key:

```text
OPENAI_API_KEY=your-openai-key-here
ANTHROPIC_API_KEY=your-anthropic-key-here
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
```

Use either OpenAI or Anthropic. The MVP only needs one working provider.

### 4. Run the pipeline in demo mode

Demo mode does not require a real API key.

```bash
python src/main.py --demo
```

## Main commands

```bash
python src/main.py --demo
python src/main.py --stage ingest
python src/main.py --stage brief --content-type linkedin --topic "AI infrastructure energy strategy for data centres"
python src/main.py --stage publish --content-type linkedin --topic "AI infrastructure energy strategy for data centres"
python src/main.py --stage compare
python src/main.py --stage evaluate
```

## Prompt tracking and AI tool governance

The project explicitly tracks meaningful AI-assisted work in `PROJECT_REQUIREMENTS.md` and `docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md`.

Tracked tools include:

- ChatGPT for project analysis, documentation, prompt templates, and evaluation strategy
- OpenAI Codex for Python code generation, debugging, and refactoring
- Claude for alternative reasoning, review, and prompt refinement
- Claude Code for optional coding-agent workflow, codebase navigation, and implementation support

Each meaningful prompt entry tracks:

- date
- AI tool
- prompt purpose
- summary of prompt
- output or decision
- affected files
- human review
- cost or limit note

## API cost, tier, and limit monitoring

API usage is documented in:

- `docs/API_COST_AND_LIMIT_MONITORING.md`
- `docs/API_USAGE_LOG.md`

Control rules:

1. Use demo mode before paid API calls.
2. Avoid repeated full-pipeline API calls during debugging.
3. Save generated outputs under `outputs/`.
4. Keep prompts focused and avoid unnecessary long context.
5. Store API keys only in `.env`.
6. Do not commit `.env` to GitHub.
7. Check provider dashboards for cost, tier, and usage-limit status.
8. Update the API usage log after meaningful API use.

## Limitations

This MVP does not implement a full RAG system, embeddings, vector databases, automated web monitoring, automated social-media publishing, or analytics dashboards.

These features are intentionally documented as stretch features because the required MVP focuses on markdown document ingestion, primary and secondary knowledge bases, LLM API integration, reusable prompt templates, content pipeline automation, uniqueness evidence, and Kanban/specs discipline.

The project uses markdown-based context injection to demonstrate the core RAG concept without adding unnecessary technical complexity.

## Future Development: RAG-Enabled AI Consulting and Integration Layer

The current MVP introduces the core idea behind Retrieval-Augmented Generation by using markdown documents as controlled context for LLM prompts. A future development version will extend this into a full RAG-enabled knowledge layer.

Planned RAG development path:

1. Advanced markdown retrieval
2. Embeddings and vector search
3. Full RAG pipeline
4. Dynamic and regularly updated knowledge base
5. Source-aware output and retrieval logs
6. Human-approved source refresh process

Full details are documented in `docs/RAG_DEVELOPMENT_ROADMAP.md`.
