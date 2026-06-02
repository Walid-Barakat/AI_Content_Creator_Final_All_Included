# AI Content Creator Project Requirements Analysis, Clarification, Brainstorming, and Evaluation Fulfilment Plan

## 1. Executive conclusion

The project should be implemented as a focused, evidence-driven AI content automation system, not as a simple content-writing chatbot. The strongest interpretation is:

**i@work Energy AI Content Studio**

A Python-based AI content creation system that uses company-specific markdown documents and industry-specific markdown research to generate differentiated, brand-aligned, and publication-ready content for the energy sector, especially around **Energy AI Transformation and AI Infrastructure Energy Strategy**.

The system must prove that it can produce content that is more specific, more strategic, and more brand-aware than a generic ChatGPT prompt. The evaluation will likely reward three things:

1. A working technical MVP built in Python with LLM API integration.
2. Clear project-management evidence through Trello Kanban, WIP rules, screenshots, and change tracking.
3. Demonstrable uniqueness through comparison between generic ChatGPT output and the custom knowledge-base-driven system.

The safest project strategy is to keep the MVP narrow, complete, and well-documented. Full vector RAG, automated social media publishing, advanced market monitoring, and sophisticated competitor intelligence should be treated as stretch features only.

---

## 2. Core project interpretation

The project asks for an **AI Content Creator** that serves as a bridge between a company or consultant and future customers. The project brief emphasizes brand identity, business objectives, intelligent content generation, unique outputs, two knowledge bases, and advanced prompt engineering.

For this project, the company is **i@work**, positioned as a Bonn-based consultancy focused on:

- Energy AI Transformation
- AI Infrastructure Energy Strategy
- Sustainable energy systems
- Energy informatics
- Grid, carbon, storage, and resilience strategy
- Data-centre power and AI infrastructure energy planning

The project should therefore become an industry-specific content studio for energy transition and power-sector planning. The system should create outputs such as:

- LinkedIn thought-leadership posts
- Website service sections
- Client outreach emails
- Executive briefs
- Policy or market insight notes
- Consulting offer descriptions

The essential value proposition is:

**Generic AI creates general content. The i@work Energy AI Content Studio creates strategic, energy-specific, company-aligned content using controlled knowledge bases and reusable prompt templates.**

---

## 3. Main requirement clusters

The requirements can be grouped into eight evaluation clusters.

| Cluster | Requirement meaning | What must be submitted as evidence |
|---|---|---|
| Technical integration | Connect to an LLM API and automate generation | Python files, `.env.example`, terminal output, generated content |
| Markdown processing | Read and process markdown documents from knowledge bases | `document_processor.py`, markdown files, demo output |
| Two knowledge bases | Separate company and industry context | `knowledge_base/primary/` and `knowledge_base/secondary/` |
| Content pipeline | Implement document to monitor to brief to publish to iterate | `content_pipeline.py`, README workflow, screenshots |
| Prompt engineering | Use reusable advanced templates | `prompt_templates.py`, `/templates`, prompt tracking log |
| Uniqueness evidence | Compare custom output with generic ChatGPT | comparison report, scoring table, before and after examples |
| Project management | Use Trello Kanban with ACFT0520, WIP, DoD, screenshots | Trello board screenshots, card links, WIP policy |
| Specs-driven development | Maintain `PROJECT_REQUIREMENTS.md` with scope, FRs, acceptance criteria, prompt log, change log | root-level `PROJECT_REQUIREMENTS.md` |

---

## 4. Critical clarification of confusing points

### 4.1 RAG is not required for the MVP

The requirements mention RAG concepts, vector databases, and embeddings, but they clearly state that a full RAG pipeline is optional. The MVP only needs to:

1. Read markdown files.
2. Parse or extract relevant text.
3. Feed selected context into the LLM prompt.
4. Generate content using this context.

Recommended wording for your report:

> This project implements a lightweight document-grounded generation workflow using markdown-based knowledge bases and prompt context. Full vector search, embeddings, and external RAG infrastructure are treated as optional stretch features outside the MVP.

### 4.2 Markdown processing means real file ingestion

It is not enough to manually paste context into prompts. The system should include Python code that reads markdown files from folders such as:

```text
knowledge_base/primary/brand_guidelines.md
knowledge_base/primary/product_specs.md
knowledge_base/secondary/market_trends.md
knowledge_base/secondary/competitor_analysis.md
```

The code should return structured text chunks or dictionaries such as:

```python
{
    "source": "brand_guidelines.md",
    "knowledge_base": "primary",
    "content": "..."
}
```

### 4.3 The Trello board is part of the grade

The Trello board is not optional evidence. The requirements ask for:

- One shared board
- Board name containing `ACFT0520`
- Kanban workflow lists
- Granular cards
- Visible WIP limit or Definition of Done
- Links from cards to requirement IDs
- Change tracking
- Three full-board screenshots: planning, midpoint, final

### 4.4 PROJECT_REQUIREMENTS.md is a central deliverable

This file should not be treated as a small note. It should act as the project contract. It must include:

- MVP scope
- Out-of-scope items
- Functional requirements
- Acceptance criteria
- Kanban card references
- AI coding-agent rules
- Prompt tracking log
- Change log

### 4.5 Uniqueness must be demonstrated, not only claimed

A strong final submission must include a side-by-side comparison:

1. Generic ChatGPT output from a broad prompt.
2. Custom system output using i@work and energy-sector context.
3. Scoring table showing the difference.
4. Explanation of why the custom output is stronger.

---

## 5. Recommended MVP scope

### 5.1 MVP objective

Build a Python automation framework that ingests company and industry markdown documents, generates a content brief, creates publication-ready content using an LLM API, and evaluates the output against brand, industry, and uniqueness criteria.

### 5.2 MVP content types

Limit the MVP to five content types:

1. LinkedIn thought-leadership post
2. Website service section
3. Client outreach email
4. Executive insight brief
5. Policy or market insight note

This scope is broad enough to demonstrate value but narrow enough to finish in two weeks.

### 5.3 Out-of-scope for MVP

Keep these out of the MVP unless the core system is complete:

- Full vector database RAG
- Embeddings and semantic search
- Automated LinkedIn publishing
- Live market data APIs
- Advanced competitor scraping
- Multi-user dashboard
- Production deployment
- Authentication and user roles

### 5.4 Optional stretch features

If time remains, add one or two only:

- Simple vector search using FAISS or Chroma
- Streamlit interface
- Content calendar generator
- Automated quality score export to JSON
- Competitor-style comparison template
- Cost tracker for LLM API usage

---

## 6. Evaluation fulfilment matrix

| Requirement | How to fulfil it | Evidence to submit | Acceptance criterion |
|---|---|---|---|
| Integrate with relevant APIs | Use OpenAI or Anthropic API through `llm_integration.py` | Code, `.env.example`, generated output screenshot | User can run one command and receive generated content |
| Process markdown documents | Use Python to read `.md` files from primary and secondary folders | `document_processor.py`, sample terminal output | System loads at least one primary and one secondary markdown file |
| Build Python automation framework | Create modular source files in `/src` | GitHub repo structure | Workflow runs through `main.py` |
| Configure VSCode agent | Add `config/vscode_agent.json` and document rules | Config file and README section | Development rules are visible and explainable |
| Maintain PROJECT_REQUIREMENTS.md | Create full requirements file at repo root | Root-level markdown file | Includes scope, FRs, acceptance criteria, Kanban references, prompt log, change log |
| Implement primary knowledge base | Add brand, service, and positioning markdown docs | `/knowledge_base/primary/` files | Content output reflects i@work positioning |
| Implement secondary research layer | Add market trend and industry context markdown docs | `/knowledge_base/secondary/` files | Content output includes energy-sector context |
| Create content pipeline | Implement document, monitor, brief, publish, iterate stages | `content_pipeline.py`, README diagram | Pipeline stages are visible in code and output |
| Demonstrate uniqueness | Compare generic and custom content | `outputs/comparison_generic_vs_custom.md` | Custom output is demonstrably more specific and brand-aligned |
| Use prompt templates | Create reusable prompt templates | `prompt_templates.py`, `/templates` | At least three templates can be reused |
| Use Trello Kanban | Create ACFT0520 board with WIP and cards | 3 board screenshots | Board has granular cards, workflow stages, and DoD or WIP policy |
| Track AI prompts | Maintain prompt log | `PROJECT_REQUIREMENTS.md` | Meaningful coding, debugging, and architecture prompts are recorded |
| Track scope changes | Maintain change log | `PROJECT_REQUIREMENTS.md` | Any removed or deferred feature is documented |

---

## 7. Functional requirements proposal

Use these IDs in `PROJECT_REQUIREMENTS.md` and Trello card titles.

| ID | Functional requirement | Acceptance criteria |
|---|---|---|
| FR-001 | The system shall load markdown files from the primary knowledge base | At least two primary `.md` files are read and included in context |
| FR-002 | The system shall load markdown files from the secondary research layer | At least two secondary `.md` files are read and included in context |
| FR-003 | The system shall classify or accept a requested content type | User can select LinkedIn post, website section, email, executive brief, or market note |
| FR-004 | The system shall generate a structured content brief | Output includes audience, objective, key messages, sources, and tone |
| FR-005 | The system shall generate publication-ready content | Output is saved to `/outputs` as markdown |
| FR-006 | The system shall use reusable prompt templates | At least three templates exist and are called by code |
| FR-007 | The system shall call an LLM API | API response is received and saved |
| FR-008 | The system shall compare custom output against generic output | A comparison markdown file is produced |
| FR-009 | The system shall score content quality | Output includes brand fit, industry relevance, originality, clarity, and factual caution scores |
| FR-010 | The system shall support human review and iteration | User feedback can be passed into a refinement function or prompt |
| FR-011 | The repository shall include VSCode agent configuration | `config/vscode_agent.json` exists and is documented |
| FR-012 | The repository shall maintain requirements, prompt log, and change log | `PROJECT_REQUIREMENTS.md` includes all required sections |

---

## 8. Non-functional requirements proposal

| ID | Non-functional requirement | Acceptance criteria |
|---|---|---|
| NFR-001 | Maintainability | Code is modular and separated into source files |
| NFR-002 | Reproducibility | README explains setup and execution steps |
| NFR-003 | Security | API keys are stored in `.env`, not committed |
| NFR-004 | Transparency | Generated output identifies which knowledge-base files were used |
| NFR-005 | Cost awareness | API cost or free-tier usage is documented |
| NFR-006 | Simplicity | MVP works without full vector RAG |
| NFR-007 | Traceability | Trello cards link to requirement IDs |
| NFR-008 | Quality control | Outputs are evaluated with a consistent rubric |

---

## 9. Recommended repository structure

```text
ai-content-creator/
├── src/
│   ├── document_processor.py
│   ├── knowledge_base.py
│   ├── prompt_templates.py
│   ├── content_pipeline.py
│   ├── llm_integration.py
│   ├── quality_checker.py
│   └── main.py
├── knowledge_base/
│   ├── primary/
│   │   ├── brand_guidelines.md
│   │   ├── service_offerings.md
│   │   ├── strategic_positioning.md
│   │   └── past_content/
│   │       └── sample_linkedin_post.md
│   └── secondary/
│       ├── market_trends.md
│       ├── energy_ai_use_cases.md
│       ├── ai_infrastructure_energy_strategy.md
│       └── competitor_analysis.md
├── templates/
│   ├── linkedin_post_template.md
│   ├── website_service_template.md
│   ├── outreach_email_template.md
│   ├── executive_brief_template.md
│   └── market_note_template.md
├── outputs/
│   ├── generated_content/
│   ├── briefs/
│   ├── comparisons/
│   └── quality_scores/
├── config/
│   └── vscode_agent.json
├── screenshots/
│   ├── p2-kanban-planning.png
│   ├── p2-kanban-midpoint.png
│   └── p2-kanban-final.png
├── PROJECT_REQUIREMENTS.md
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## 10. Knowledge-base design

### 10.1 Primary knowledge base: i@work company context

Purpose: maintain brand consistency, strategic alignment, and company-specific voice.

Recommended files:

| File | Purpose |
|---|---|
| `brand_guidelines.md` | Tone, writing style, banned generic phrases, preferred terminology |
| `service_offerings.md` | Consulting services and client problems |
| `strategic_positioning.md` | Energy AI Transformation and AI Infrastructure Energy Strategy positioning |
| `target_audiences.md` | Utilities, data centres, investors, public-sector actors, clean-tech firms |
| `past_content/sample_linkedin_post.md` | Example of preferred output style |

Suggested i@work brand rules:

- Use a strategic consulting tone.
- Be specific to energy systems, power-sector planning, and AI infrastructure.
- Avoid empty AI hype.
- Use language such as grid connection, PPAs, storage, flexibility, digital twins, resilience, carbon accounting, load forecasting, and power-sector transformation.
- Write for decision-makers, not only technical developers.
- Connect AI to practical energy-system outcomes.

### 10.2 Secondary research layer: industry context

Purpose: provide market, technical, and policy context.

Recommended files:

| File | Purpose |
|---|---|
| `market_trends.md` | Energy transition, AI, grid modernization, data-centre power demand |
| `energy_ai_use_cases.md` | Forecasting, VPPs, predictive maintenance, flexibility, digital twins |
| `ai_infrastructure_energy_strategy.md` | Data-centre power, grid, PPAs, storage, carbon, cooling, resilience |
| `competitor_analysis.md` | Generic competitor positioning and differentiation |
| `customer_feedback.md` | Simulated customer pain points and messaging needs |

---

## 11. Content pipeline clarification

The required workflow is:

```text
Document -> Monitor -> Brief -> Publish -> Iterate
```

A strong MVP implementation should interpret each stage as follows.

| Stage | Meaning | Python implementation | Output evidence |
|---|---|---|---|
| Document | Read markdown from both knowledge bases | `document_processor.py` | Loaded context preview |
| Monitor | Identify content need, audience, trend, and brand relevance | `content_pipeline.py` | Monitor summary or content opportunity statement |
| Brief | Convert context into a content brief | `content_pipeline.py` | `/outputs/briefs/*.md` |
| Publish | Generate final content | `llm_integration.py` and `content_pipeline.py` | `/outputs/generated_content/*.md` |
| Iterate | Review and improve output based on feedback | `quality_checker.py` or refinement prompt | revised output and score comparison |

Example pipeline output:

```text
Content request: LinkedIn post on data-centre energy strategy
Primary context used: brand_guidelines.md, strategic_positioning.md
Secondary context used: ai_infrastructure_energy_strategy.md, market_trends.md
Generated brief: outputs/briefs/data_centre_energy_strategy_brief.md
Generated content: outputs/generated_content/linkedin_data_centre_energy_strategy.md
Quality score: outputs/quality_scores/linkedin_data_centre_energy_strategy_score.json
Comparison: outputs/comparisons/generic_vs_custom_data_centre.md
```

---

## 12. AI agents team structure

The requirement mentions a project team of AI Agents. Treat this as a simulated project team, with each agent having a clear role.

| AI agent | Role | Main responsibilities | Trello label |
|---|---|---|---|
| Project Manager Agent | Delivery control | Scope, timeline, Kanban, WIP, risks | PM |
| Business Analyst Agent | Requirements | FRs, acceptance criteria, change log | Specs |
| Energy Domain Agent | Sector quality | Energy terminology, use cases, market relevance | Domain |
| Knowledge Base Agent | Markdown content | Primary and secondary KB files | KB |
| Prompt Engineer Agent | Prompt quality | Templates, prompt testing, output control | Prompts |
| Python Developer Agent | Implementation | Source files, API integration, automation | Dev |
| QA Agent | Testing and evaluation | Uniqueness comparison, scoring, tests | QA |
| Documentation Agent | Submission package | README, screenshots, final report | Docs |

This helps you explain teamwork even if the practical implementation is done individually.

---

## 13. Prompt engineering strategy

The prompt templates should include consistent controls.

### 13.1 Core prompt components

Every advanced prompt should include:

1. Role definition
2. Company context
3. Industry context
4. Content type
5. Target audience
6. Business objective
7. Tone and style rules
8. Anti-generic rules
9. Factual caution rules
10. Output structure
11. Quality review instruction

### 13.2 Example reusable template

```text
You are the i@work Energy AI Content Studio.

Use the provided company knowledge base and industry research layer to generate content.

Company positioning:
{primary_context}

Industry context:
{secondary_context}

Content type:
{content_type}

Target audience:
{target_audience}

Business objective:
{business_objective}

Style rules:
- Use a strategic consulting tone.
- Avoid generic AI hype.
- Use specific energy-sector terminology.
- Do not invent statistics, regulations, or client claims.
- Make assumptions explicit.

Output required:
1. Content brief
2. Final content
3. Brand-fit explanation
4. Factual-risk warning
5. Suggested iteration
```

### 13.3 Anti-generic language rules

The system should avoid phrases such as:

- AI is revolutionizing everything
- In today’s fast-paced digital world
- Unlock the power of AI
- Game changer
- Seamless transformation
- Cutting-edge solutions without specific meaning

Replace them with concrete energy-sector wording:

- Grid connection constraints
- Renewable forecasting
- Load flexibility
- PPAs and clean electricity procurement
- Storage dispatch
- Carbon accounting
- Digital twins
- Resilience planning
- Data-centre power strategy

---

## 14. Uniqueness demonstration method

This is one of the most important evaluation areas.

### 14.1 Test design

Use the same topic for both outputs:

**Topic:** AI infrastructure energy strategy for data centres

Generic baseline prompt:

```text
Write a LinkedIn post about AI and energy.
```

Custom system prompt:

```text
Use the i@work primary knowledge base and the secondary energy research layer to write a LinkedIn post for data-centre developers, utilities, investors, and public-sector actors about AI infrastructure energy strategy.
```

### 14.2 Comparison table

| Criterion | Generic ChatGPT output | i@work custom output |
|---|---|---|
| Brand alignment | No company voice | Uses i@work positioning |
| Industry specificity | Broad AI and energy language | Mentions grid connection, PPAs, storage, carbon, resilience |
| Audience fit | General audience | Senior energy and infrastructure decision-makers |
| Strategic depth | Inspirational but vague | Connects AI growth to power-sector planning |
| Originality | Similar to common AI posts | Distinct viewpoint based on two knowledge bases |
| Factual caution | May overclaim | Avoids unsupported statistics and flags assumptions |
| Business value | Low | Supports consulting positioning and lead generation |

### 14.3 Scoring rubric

| Criterion | Score 1 to 5 | Evidence |
|---|---:|---|
| Brand fit |  | Uses i@work positioning and tone |
| Industry relevance |  | Specific to energy-sector concepts |
| Audience alignment |  | Written for the selected stakeholder group |
| Originality |  | Clearly different from generic baseline |
| Factual caution |  | Avoids unsupported claims |
| Clarity |  | Easy to understand and ready to publish |
| Business usefulness |  | Supports positioning, outreach, or client education |

### 14.4 Evidence files to submit

```text
outputs/comparisons/generic_prompt.txt
outputs/comparisons/generic_output.md
outputs/comparisons/custom_prompt.txt
outputs/comparisons/custom_output.md
outputs/comparisons/comparison_scorecard.md
```

---

## 15. Trello Kanban board design

### 15.1 Board name

```text
ACFT0520 - Project 2 - AI Agents - i@work Energy AI Content Studio
```

### 15.2 Recommended lists

1. Project Brief and Requirements
2. Backlog
3. Ready
4. In Progress, WIP Limit: 3
5. Review and Testing
6. Blocked
7. Done
8. Change Log

### 15.3 Visible Definition of Done

Put this in the board description or as a pinned card:

```text
Definition of Done:
A task is Done only when code or documentation is complete, acceptance criteria are met, related files are committed to GitHub, evidence is captured where needed, and the Trello card links to the related requirement ID in PROJECT_REQUIREMENTS.md.
```

### 15.4 Column rules

| Column | Rule |
|---|---|
| Backlog | Ideas and requirements not yet ready |
| Ready | Card has requirement ID, acceptance criteria, and owner |
| In Progress | Maximum 3 active cards |
| Review and Testing | Output must be checked against acceptance criteria |
| Blocked | Card must state blocker and next action |
| Done | Evidence exists in repo or screenshots |
| Change Log | Scope changes are recorded and mirrored in `PROJECT_REQUIREMENTS.md` |

### 15.5 Suggested Trello cards

| Card title | Requirement ID | Checklist |
|---|---|---|
| Define MVP scope and out-of-scope items | FR-012 | scope, constraints, stretch features |
| Create repository structure | NFR-001 | folders, README, requirements.txt |
| Build markdown document processor | FR-001, FR-002 | read primary, read secondary, return context |
| Create i@work primary knowledge base | FR-001 | brand, services, positioning |
| Create energy secondary research layer | FR-002 | trends, use cases, competitor analysis |
| Build prompt templates | FR-006 | LinkedIn, website, email, brief |
| Integrate LLM API | FR-007 | `.env`, API wrapper, test call |
| Build content pipeline | FR-003 to FR-005 | document, monitor, brief, publish, iterate |
| Add quality checker | FR-009 | scoring criteria, output file |
| Create generic vs custom comparison | FR-008 | generic output, custom output, scorecard |
| Configure VSCode agent | FR-011 | config file, README explanation |
| Maintain prompt tracking log | FR-012 | architecture, coding, debugging, testing prompts |
| Take planning screenshot | PM-001 | full board visible |
| Take midpoint screenshot | PM-002 | full board visible |
| Take final screenshot | PM-003 | full board visible |
| Prepare final submission package | DOC-001 | report, code, outputs, screenshots |

---

## 16. PROJECT_REQUIREMENTS.md recommended structure

```markdown
# PROJECT_REQUIREMENTS.md

## 1. Project overview
Project name, team name, concept, duration, and objective.

## 2. MVP scope
What the project will deliver.

## 3. Out-of-scope items
Vector RAG, automated publishing, live scraping, and other deferred features.

## 4. Stakeholders and users
Primary user, target audience, instructor/evaluator.

## 5. Functional requirements
FR table with IDs, acceptance criteria, and Trello references.

## 6. Non-functional requirements
Security, maintainability, reproducibility, transparency, cost awareness.

## 7. Technical architecture
Folder structure and module responsibilities.

## 8. Knowledge-base design
Primary and secondary KB descriptions.

## 9. Content pipeline
Document -> Monitor -> Brief -> Publish -> Iterate.

## 10. Kanban board reference
Board name, WIP policy, DoD, screenshot filenames.

## 11. AI coding-agent rules
Rules for code generation, testing, security, documentation, and refactoring.

## 12. Prompt tracking log
Meaningful prompts that shaped code, architecture, debugging, tests, and documentation.

## 13. Change log
Scope changes, decisions, date, reason, impact.

## 14. Acceptance checklist
Final checklist before submission.
```

---

## 17. VSCode agent configuration idea

The file `config/vscode_agent.json` should document how the coding agent is expected to behave.

Example:

```json
{
  "project_name": "i@work Energy AI Content Studio",
  "rules": [
    "Follow PROJECT_REQUIREMENTS.md as the source of truth.",
    "Do not hardcode API keys.",
    "Use modular Python files in the src directory.",
    "Keep markdown knowledge bases separate from source code.",
    "Write clear comments for beginner readability.",
    "Document meaningful implementation prompts in the prompt tracking log.",
    "Do not add vector RAG unless the MVP is complete."
  ],
  "mvp_priority": [
    "Markdown ingestion",
    "Two knowledge bases",
    "Prompt templates",
    "LLM API integration",
    "Content pipeline",
    "Generic vs custom comparison",
    "Documentation and screenshots"
  ]
}
```

---

## 18. Testing and validation plan

### 18.1 Manual tests

| Test | Expected result |
|---|---|
| Run `python src/main.py` | System asks for or uses a content request |
| Load primary KB | Brand and positioning content appears in context preview |
| Load secondary KB | Industry content appears in context preview |
| Generate LinkedIn post | Output saved as markdown |
| Generate content brief | Brief includes audience, topic, objective, and source basis |
| Run comparison | Generic and custom outputs are saved and scored |
| Run iteration | Revised output improves based on feedback |

### 18.2 Optional automated tests

Add a simple `tests/` folder only if time allows:

```text
tests/
├── test_document_processor.py
├── test_knowledge_base.py
└── test_prompt_templates.py
```

Example acceptance logic:

- `load_markdown_files()` returns a non-empty list.
- Loaded documents include a filename and content.
- Prompt builder includes both primary and secondary context.
- Output folder is created if missing.

---

## 19. Brainstormed content scenarios

Use these as demo cases.

### Scenario 1: Data-centre power strategy

Content type: LinkedIn post
Audience: data-centre developers, utilities, investors
Topic: why AI infrastructure needs power-sector planning
Expected keywords: grid connection, clean electricity, PPAs, storage, carbon accounting, resilience

### Scenario 2: AI for grid optimization

Content type: executive brief
Audience: utility executives
Topic: using AI for forecasting, congestion, flexibility, and operational resilience
Expected keywords: load forecasting, renewable forecasting, dispatch, digital twins, VPPs

### Scenario 3: EU-MENA energy cooperation

Content type: market insight note
Audience: public-sector and institutional partners
Topic: AI-enabled energy transformation and regional energy security
Expected keywords: institutional capacity building, long-term scenarios, renewable policy, clean-tech investment

### Scenario 4: Clean-tech investor outreach

Content type: outreach email
Audience: clean-tech investors
Topic: AI-enabled flexibility and storage advisory
Expected keywords: bankability, CAPEX, flexibility value, PPAs, VPPs, risk reduction

### Scenario 5: Website service page

Content type: website section
Audience: potential clients
Topic: i@work Energy AI Transformation Consulting
Expected keywords: roadmap, implementation, energy informatics, grid, storage, carbon, resilience

---

## 20. Final deliverables checklist

### Code and technical files

- [ ] `src/document_processor.py`
- [ ] `src/knowledge_base.py`
- [ ] `src/prompt_templates.py`
- [ ] `src/content_pipeline.py`
- [ ] `src/llm_integration.py`
- [ ] `src/quality_checker.py`
- [ ] `src/main.py`
- [ ] `requirements.txt`
- [ ] `.env.example`
- [ ] `.gitignore`

### Knowledge-base files

- [ ] `knowledge_base/primary/brand_guidelines.md`
- [ ] `knowledge_base/primary/service_offerings.md`
- [ ] `knowledge_base/primary/strategic_positioning.md`
- [ ] `knowledge_base/secondary/market_trends.md`
- [ ] `knowledge_base/secondary/energy_ai_use_cases.md`
- [ ] `knowledge_base/secondary/ai_infrastructure_energy_strategy.md`
- [ ] `knowledge_base/secondary/competitor_analysis.md`

### Prompt files

- [ ] `templates/linkedin_post_template.md`
- [ ] `templates/website_service_template.md`
- [ ] `templates/outreach_email_template.md`
- [ ] `templates/executive_brief_template.md`
- [ ] `templates/market_note_template.md`

### Documentation

- [ ] `PROJECT_REQUIREMENTS.md`
- [ ] `README.md`
- [ ] `config/vscode_agent.json`
- [ ] prompt tracking log
- [ ] change log

### Evaluation evidence

- [ ] generic ChatGPT baseline output
- [ ] custom system output
- [ ] comparison scorecard
- [ ] quality scoring report
- [ ] generated content samples
- [ ] terminal screenshots
- [ ] Trello planning screenshot
- [ ] Trello midpoint screenshot
- [ ] Trello final screenshot

---

## 21. Main risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Scope becomes too large | MVP not finished | Keep vector RAG and publishing out of scope |
| Content sounds generic | Fails uniqueness requirement | Use company KB, industry KB, anti-generic prompt rules, comparison scoring |
| API integration fails | Technical requirement incomplete | Prepare fallback mock LLM mode but document real API integration attempt |
| Trello evidence incomplete | Project-management marks lost | Take screenshots at planning, midpoint, and final stages |
| PROJECT_REQUIREMENTS.md is weak | Specs-driven requirement not fulfilled | Treat it as a central deliverable from Day 1 |
| Markdown processing is superficial | Document processing requirement weak | Show terminal output listing loaded files and extracted context |
| Prompt tracking is missing | Evaluation gap | Log only meaningful prompts that shaped code, architecture, debugging, or tests |
| Generated claims are unsupported | Credibility risk | Add factual caution rules and source basis notes |

---

## 22. Two-week execution plan

| Day | Focus | Output |
|---|---|---|
| Day 1 | Scope and requirements | PROJECT_REQUIREMENTS.md draft, Trello board created |
| Day 2 | Repository setup | Folder structure, README draft, `.env.example` |
| Day 3 | Primary knowledge base | Brand, services, positioning markdown files |
| Day 4 | Secondary research layer | Market trends, AI use cases, competitor analysis |
| Day 5 | Markdown processor | `document_processor.py`, context preview |
| Day 6 | Prompt templates | reusable templates for 3 to 5 content types |
| Day 7 | LLM integration | API wrapper and first generated output |
| Day 8 | Pipeline implementation | document to monitor to brief to publish to iterate |
| Day 9 | Quality checker | scoring rubric and output evaluation |
| Day 10 | Generic vs custom comparison | comparison files and scorecard |
| Day 11 | VSCode agent and documentation | `vscode_agent.json`, README improvement |
| Day 12 | Testing and screenshots | terminal outputs, midpoint or final Trello screenshots |
| Day 13 | Final report and cleanup | final samples, acceptance checklist |
| Day 14 | Submission package | complete repo, screenshots, final review |

---

## 23. Best final narrative for the project report

Use this positioning in the final report:

> The i@work Energy AI Content Studio demonstrates how a content-generation system can move beyond generic AI output by combining company-specific strategic positioning with industry-specific energy research. The project implements a Python automation workflow that processes markdown documents from two knowledge bases, generates content briefs, creates publication-ready content through an LLM API, and evaluates output quality through brand, industry, originality, and factual caution criteria. The MVP focuses on markdown-grounded generation rather than full vector RAG, in line with the project scope and time constraints.

---

## 24. What will likely impress evaluators

The strongest grade signals will be:

1. Clear `PROJECT_REQUIREMENTS.md` with FR IDs and acceptance criteria.
2. Trello board with visible WIP limit and Definition of Done.
3. Granular Trello cards linked to FR IDs.
4. Working Python code that reads real markdown files.
5. At least one successful LLM API generation.
6. Clear separation between primary and secondary knowledge bases.
7. Reusable prompt templates.
8. Generic vs custom comparison with scoring.
9. Screenshots proving planning, progress, and final state.
10. Honest documentation of what is MVP and what is stretch.

---

## 25. Recommended final project title

**ACFT0520 Project 2: i@work Energy AI Content Studio**

Subtitle:

**A Python-based AI content automation system for Energy AI Transformation and AI Infrastructure Energy Strategy**

---

## 26. Source basis

This analysis is based on the uploaded project documents:

1. `Project AI Content Creator.pdf`
2. `Project Requirements -AI Content Creator.docx`

The project concept, two-knowledge-base requirement, energy-sector focus, i@work positioning, content pipeline, Python stack, Trello Kanban evidence, `PROJECT_REQUIREMENTS.md`, prompt tracking, and uniqueness requirements are all derived from these documents.
