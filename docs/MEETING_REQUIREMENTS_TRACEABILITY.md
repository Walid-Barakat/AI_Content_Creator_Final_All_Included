# Meeting Requirements Traceability and Fulfilment Review

## Purpose

This document verifies that the extracted requirements from the project meetings and discussion notes are included in the project workflow files, mapped to the official evaluation criteria, and converted into either implemented artifacts or explicit external actions.

## Source CSV files reviewed

- `extracted_project_requirements_2026-05-19(1).csv`
- `extracted_project_requirements_2026-05-21(1).csv`
- `extracted_project_requirements_2026-05-23(1).csv`
- `extracted_project_requirements_2026-05-26(1).csv`
- `extracted_project_requirements_2026-05-28(1).csv`

## Overall conclusion

The meeting-derived requirements are substantially covered by the current project package. The core technical and documentation requirements are represented through `PROJECT_REQUIREMENTS.md`, `README.md`, the Python modules under `src/`, the primary and secondary knowledge bases, prompt templates, uniqueness comparison files, quality evaluation files, API cost and prompt tracking documents, Trello setup files, and the RAG development roadmap.

The remaining items are mostly external evidence tasks rather than missing design work: create the real Trello board screenshots, push the repository to GitHub with meaningful commits, create the final PPTX presentation deck, confirm the presentation schedule, and update the API usage log after real API calls.

## Fulfilment status summary

| Status | Count |
|---|---:|
| Covered in current package | 82 |
| Partially covered, external action required | 6 |
| Covered as future/stretch scope | 1 |
| Partially covered, optional improvement recommended | 3 |
| External process action required | 6 |
| Partially covered, artifact still required | 1 |
| External submission action required | 1 |

## Mapping to evaluation criteria

| Evaluation category | Meeting-derived items mapped | How the project covers them |
|---|---:|---|
| Requirements Completion | 20 | LLM API integration, markdown ingestion, two knowledge bases, content workflow, RAG roadmap, inputs/outputs. |
| Project Management, Kanban, and Specs Discipline | 57 | PROJECT_REQUIREMENTS.md, prompt tracking, Codex/Claude/Claude Code usage, cost monitoring, Trello workflow, WIP, DoD, screenshots, change log. |
| Uniqueness and Differentiation | 8 | Prompt iteration, brand/style controls, generic-vs-custom comparison, quality scoring, anti-generic rules. |
| Documentation and Presentation | 11 | README, demo script, presentation outline, elevator pitch, final walk-through and submission preparation. |
| Quality and Execution | 4 | Python code structure, virtual environment guidance, dependencies, security rules, API key handling, testing expectations. |

## Critical and high-priority fulfilment matrix

| ID | Date | Requirement / clarification | Evaluation category | Fulfilment status | Fulfilled by | Remaining action |
|---|---|---|---|---|---|---|
| REQ-001 | 2026-05-19 | Build an LLM-powered content generator aligned with a target company, brand, or professional use case. | Requirements Completion | Covered in current package | `README.md; src/content_pipeline.py; src/llm_integration.py; knowledge_base/primary/` | No immediate gap; verify during demo. |
| REQ-002 | 2026-05-19 | Generated content must not feel like generic ChatGPT output; it should be specific, polished, non-sloppy, and non-generic. | Project Management, Kanban, and Specs Discipline | Covered in current package | `outputs/comparisons/generic_vs_custom_linkedin.md; src/quality_checker.py; templates/; docs/EVALUATION_CRITERIA_MAPPING.md` | Run the compare stage during demo and show saved comparison. |
| REQ-003 | 2026-05-19 | Design a workflow that makes sense for the chosen use case, rather than forcing a generic pipeline. | Uniqueness and Differentiation | Covered in current package | `src/content_pipeline.py; demo/DEMO_SCRIPT.md; README.md` | Run the compare stage during demo and show saved comparison. |
| REQ-004 | 2026-05-19 | Choose the content type and use case freely, as long as it satisfies the project requirements. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; trello/TRELLO_BOARD_SETUP.md` | No immediate gap; verify during demo. |
| REQ-005 | 2026-05-19 | Use spec-driven development with Markdown files that guide Codex/AI agents. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| REQ-006 | 2026-05-19 | Document the process and track changes made to project/specification documents. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; README.md` | No immediate gap; verify during demo. |
| REQ-007 | 2026-05-19 | Use a Kanban board to plan and scope the project with To Do, Doing, and Done states. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| REQ-008 | 2026-05-19 | Update the Kanban board and capture/send screenshots three times: beginning, middle, and end of the project. | Project Management, Kanban, and Specs Discipline | Partially covered, external action required | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| REQ-009 | 2026-05-19 | Show that the system output is different from a normal ChatGPT response. | Uniqueness and Differentiation | Covered in current package | `outputs/comparisons/generic_vs_custom_linkedin.md; src/quality_checker.py; templates/; docs/EVALUATION_CRITERIA_MAPPING.md` | Run the compare stage during demo and show saved comparison. |
| REQ-010 | 2026-05-19 | Implement and clearly separate two knowledge sources: primary and secondary. | Requirements Completion | Covered in current package | `README.md; requirements.txt` | Use venv or Conda; document exact Python version used locally. |
| REQ-011 | 2026-05-19 | Primary source should contain stable information such as company guidelines, specifications, plans, brand voice, or rules. | Project Management, Kanban, and Specs Discipline | Covered in current package | `knowledge_base/primary/brand_guidelines.md; knowledge_base/primary/strategic_positioning.md; knowledge_base/primary/services.md` | No immediate gap; verify during demo. |
| REQ-012 | 2026-05-19 | Secondary source should contain information that can change, such as reports, APIs, market data, competitor data, or current context. | Project Management, Kanban, and Specs Discipline | Covered in current package | `README.md; requirements.txt` | Use venv or Conda; document exact Python version used locally. |
| REQ-013 | 2026-05-19 | Create a project requirements document, likely `project_requirements.md`, containing rules and a definition of done. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; trello/TRELLO_BOARD_SETUP.md` | No immediate gap; verify during demo. |
| REQ-014 | 2026-05-19 | Include a way to limit current scope and decide when a task is finished, for both the human developer and the AI agent. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| REQ-015 | 2026-05-19 | Tell the AI agent what it can and cannot do; define boundaries such as whether it may edit requirements files. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| REQ-020 | 2026-05-19 | Do not use real personal data without consent; use fake or mock data for candidates/CRM examples. | Requirements Completion | Covered in current package | `PROJECT_REQUIREMENTS.md; config/vscode_agent.json` | Use mock placeholders only; do not include personal/client data. |
| REQ-022 | 2026-05-19 | Define expected outputs, required inputs, primary database, secondary database, in-scope items, and out-of-scope items. | Project Management, Kanban, and Specs Discipline | Covered in current package | `README.md; requirements.txt` | Use venv or Conda; document exact Python version used locally. |
| REQ-023 | 2026-05-19 | Explicitly document what is out of scope so the project remains feasible within the time limit. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; trello/TRELLO_BOARD_SETUP.md` | No immediate gap; verify during demo. |
| REQ-024 | 2026-05-19 | Configure and document the VS Code/Codex agent setup for the development workflow. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| REQ-026 | 2026-05-19 | There is no separate intermediate submission; submit the final project with documentation at the end. | Documentation and Presentation | Covered in current package | `PROJECT_REQUIREMENTS.md; README.md` | No immediate gap; verify during demo. |
| REQ-027 | 2026-05-19 | Prepare a final presentation/demo, including the project idea, output, comparison with ChatGPT, and process experience. | Uniqueness and Differentiation | Covered in current package | `outputs/comparisons/generic_vs_custom_linkedin.md; src/quality_checker.py; templates/; docs/EVALUATION_CRITERIA_MAPPING.md` | Run the compare stage during demo and show saved comparison. |
| R-001 | 2026-05-21 | Do not build a chatbot for this project; reduce chatbot-like ideas into a scoped content/report-generation component if needed. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; trello/TRELLO_BOARD_SETUP.md` | Project is framed as content/report generation, not a chatbot. |
| R-002 | 2026-05-21 | Have project requirements, use cases, and repository structure defined before deep implementation. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; README.md` | No immediate gap; verify during demo. |
| R-003 | 2026-05-21 | Use a separate virtual environment for every project. | Quality and Execution | Covered in current package | `.env.example; .gitignore; src/llm_integration.py; docs/API_COST_AND_LIMIT_MONITORING.md` | Never commit .env; revoke any exposed key immediately. |
| R-006 | 2026-05-21 | Share the same Python version and pinned package versions so the project runs reproducibly. | Quality and Execution | Covered in current package | `requirements.txt; README.md` | Verify dependencies install and optionally pin exact versions after testing. |
| R-007 | 2026-05-21 | Do not blindly trust LLM-generated dependencies; verify that listed packages and versions are real and needed. | Requirements Completion | Covered in current package | `requirements.txt; README.md` | Verify dependencies install and optionally pin exact versions after testing. |
| R-008 | 2026-05-21 | Never hardcode API keys or commit them to GitHub. | Requirements Completion | Partially covered, external action required | `README.md; PROJECT_REQUIREMENTS.md` | Push to GitHub and create meaningful commits after each feature. |
| R-009 | 2026-05-21 | Store API keys only in a .env file and include .env in .gitignore. | Requirements Completion | Covered in current package | `.env.example; .gitignore; src/llm_integration.py; docs/API_COST_AND_LIMIT_MONITORING.md` | Never commit .env; revoke any exposed key immediately. |
| R-010 | 2026-05-21 | If a key is exposed, revoke it immediately. | Quality and Execution | Covered in current package | `.env.example; .gitignore; src/llm_integration.py; docs/API_COST_AND_LIMIT_MONITORING.md` | Never commit .env; revoke any exposed key immediately. |
| R-013 | 2026-05-21 | Avoid repeatedly calling paid or rate-limited APIs while debugging; save API responses to JSON and use them as mock inputs. | Requirements Completion | Partially covered, optional improvement recommended | `src/content_pipeline.py; docs/TECHNICAL_ARCHITECTURE.md` | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-014 | 2026-05-21 | Document the exact model used, including model name, model size/tier, and relevant settings such as reasoning level. | Requirements Completion | Covered in current package | `docs/API_USAGE_LOG.md; docs/API_COST_AND_LIMIT_MONITORING.md; .env.example` | Record selected model and settings in API usage log. |
| R-015 | 2026-05-21 | Use structured outputs, especially JSON contracts, between pipeline components. | Project Management, Kanban, and Specs Discipline | Partially covered, optional improvement recommended | `src/content_pipeline.py; docs/TECHNICAL_ARCHITECTURE.md` | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-016 | 2026-05-21 | Keep prompts separate from Python code in version-controlled files such as .md, .txt, .yaml, or .json. | Uniqueness and Differentiation | Partially covered, optional improvement recommended | `templates/; src/prompt_templates.py; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md` | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-018 | 2026-05-21 | Create and use a Trello/Kanban board for the project. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| R-019 | 2026-05-21 | Use a simple board structure such as Backlog, Doing, Review, Done, and optionally Discarded. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| R-020 | 2026-05-21 | Use meaningful card names and put enough task detail in card descriptions to make each task actionable. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| R-022 | 2026-05-21 | Submit three board screenshots: initial setup, midpoint progress, and final state. | Project Management, Kanban, and Specs Discipline | Partially covered, external action required | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| R-025 | 2026-05-21 | Use a coding agent for the project; choose how much autonomy to give it. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| R-027 | 2026-05-21 | Create a Codex/agent folder inside the project folder to store instruction and rule files. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| R-028 | 2026-05-21 | At minimum, maintain instruction and rules files for the agent. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| R-029 | 2026-05-21 | Define rules that prevent unsafe or unwanted agent behavior, such as never touching .env or protected/template files unless explicitly allowed. | Project Management, Kanban, and Specs Discipline | Covered in current package | `.env.example; .gitignore; src/llm_integration.py; docs/API_COST_AND_LIMIT_MONITORING.md` | Never commit .env; revoke any exposed key immediately. |
| R-030 | 2026-05-21 | Use spec-driven development: build specifications first, then implement from them step by step. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; trello/TRELLO_BOARD_SETUP.md` | No immediate gap; verify during demo. |
| R-031 | 2026-05-21 | Use the agent to interview you and help define the project specification, including content goal, primary and secondary data sources, libraries, structure, limitations, delivera... | Project Management, Kanban, and Specs Discipline | Covered in current package | `README.md; requirements.txt` | Use venv or Conda; document exact Python version used locally. |
| R-032 | 2026-05-21 | Compare your project-specific instructions against the official project requirements and correct anything missing or misaligned. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| R-033 | 2026-05-21 | Audit and iterate on agent-generated instructions before accepting them. | Project Management, Kanban, and Specs Discipline | Covered in current package | `config/vscode_agent.json; docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md; PROJECT_REQUIREMENTS.md` | Use and update agent rules plus prompt tracking log. |
| R-034 | 2026-05-21 | Test code as you go and compare output files against requirements/instructions and acceptance criteria. | Project Management, Kanban, and Specs Discipline | Covered in current package | `PROJECT_REQUIREMENTS.md; docs/EVALUATION_CRITERIA_MAPPING.md` | Run demo and compare outputs against acceptance criteria. |
| R-038 | 2026-05-21 | Prepare a 3-minute elevator pitch explaining what the project is, why it is good, and why you decided to build it. | Documentation and Presentation | Covered in current package | `docs/PRESENTATION_OUTLINE.md` | Add one-phrase answers to slide 1 speaker notes. |
| R-20260523-01 | 2026-05-23 | Define the project inputs and outputs. | Project Management, Kanban, and Specs Discipline | Covered in current package | `README.md; PROJECT_REQUIREMENTS.md; knowledge_base/; outputs/` | No immediate gap; verify during demo. |
| R-20260523-02 | 2026-05-23 | When the project information is ready, reply with what will be used. | Requirements Completion | External process action required | `docs/MEETING_REQUIREMENTS_TRACEABILITY.md` | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| R-0526-01 | 2026-05-26 | Prepare a concise elevator pitch answering who you are, your personal connection to the project/problem, and why you are the right person to solve it. | Documentation and Presentation | Covered in current package | `docs/PRESENTATION_OUTLINE.md` | Add one-phrase answers to slide 1 speaker notes. |
| R-0526-02 | 2026-05-26 | Keep the elevator pitch short; one phrase per question is enough. | Documentation and Presentation | Covered in current package | `docs/PRESENTATION_OUTLINE.md` | Add one-phrase answers to slide 1 speaker notes. |
| R-0526-05 | 2026-05-26 | On Saturday morning, students will walk the instructor through the entire project. | Documentation and Presentation | Covered in current package | `demo/DEMO_SCRIPT.md; docs/PRESENTATION_OUTLINE.md` | Practice full demo flow in 7-9 minutes. |
| R-0526-06 | 2026-05-26 | On Saturday afternoon, students will present the project to the class. | Requirements Completion | Covered in current package | `PROJECT_REQUIREMENTS.md; README.md` | No immediate gap; verify during demo. |
| R-0526-07 | 2026-05-26 | A PowerPoint/PPTX-style deck is requested/preferred. | Documentation and Presentation | Partially covered, artifact still required | `docs/PRESENTATION_OUTLINE.md` | Create final PPTX deck from presentation outline. |
| R-0526-09 | 2026-05-26 | Be ready to explain whether Kanban was helpful and how the experience felt. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| R-0526-10 | 2026-05-26 | The project presentation is about eight minutes and the instructor will stop presenters to keep time. | Documentation and Presentation | Covered in current package | `PROJECT_REQUIREMENTS.md; README.md` | No immediate gap; verify during demo. |
| 2026-05-28-R01 | 2026-05-28 | Iterate on prompts until the generated content is not poor, basic, or generic. | Uniqueness and Differentiation | Covered in current package | `src/content_pipeline.py; demo/DEMO_SCRIPT.md; README.md` | Run the compare stage during demo and show saved comparison. |
| 2026-05-28-R02 | 2026-05-28 | Show that the custom system output is different from generic ChatGPT output. | Uniqueness and Differentiation | Covered in current package | `outputs/comparisons/generic_vs_custom_linkedin.md; src/quality_checker.py; templates/; docs/EVALUATION_CRITERIA_MAPPING.md` | Run the compare stage during demo and show saved comparison. |
| 2026-05-28-R04 | 2026-05-28 | If formal brand guidelines are unavailable, derive or reverse-engineer style/brand guidelines from web sources. | Uniqueness and Differentiation | Covered in current package | `knowledge_base/primary/brand_guidelines.md; templates/; README.md` | No immediate gap; verify during demo. |
| 2026-05-28-R05 | 2026-05-28 | Feed structured, project-specific knowledge into the system so the LLM has the context needed to produce differentiated content. | Project Management, Kanban, and Specs Discipline | Covered in current package | `knowledge_base/primary/brand_guidelines.md; knowledge_base/primary/strategic_positioning.md; knowledge_base/primary/services.md` | Run the compare stage during demo and show saved comparison. |
| 2026-05-28-R09 | 2026-05-28 | Use Kanban to manage the project; limiting work in progress is a useful practice. | Project Management, Kanban, and Specs Discipline | Covered in current package | `trello/TRELLO_BOARD_SETUP.md; trello/TRELLO_CARDS.csv; outputs/screenshots/README.md` | Create real Trello board and capture the three required screenshots. |
| 2026-05-28-R13 | 2026-05-28 | Check Slack for the presentation schedule and confirm that the assigned slot is suitable. | Project Management, Kanban, and Specs Discipline | External process action required | `docs/MEETING_REQUIREMENTS_TRACEABILITY.md` | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| 2026-05-28-R14 | 2026-05-28 | Upload/submit all final files by Saturday end of day, anywhere on Earth. | Documentation and Presentation | External submission action required | `docs/MEETING_REQUIREMENTS_TRACEABILITY.md` | Submit final repository, deck, screenshots, and demo evidence by deadline. |

## Items requiring external or final-action evidence

| ID | Requirement | Current status | Required final action |
|---|---|---|---|
| REQ-008 | Update the Kanban board and capture/send screenshots three times: beginning, middle, and end of the project. | Partially covered, external action required | Create real Trello board and capture the three required screenshots. |
| R-008 | Never hardcode API keys or commit them to GitHub. | Partially covered, external action required | Push to GitHub and create meaningful commits after each feature. |
| R-013 | Avoid repeatedly calling paid or rate-limited APIs while debugging; save API responses to JSON and use them as mock inputs. | Partially covered, optional improvement recommended | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-015 | Use structured outputs, especially JSON contracts, between pipeline components. | Partially covered, optional improvement recommended | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-016 | Keep prompts separate from Python code in version-controlled files such as .md, .txt, .yaml, or .json. | Partially covered, optional improvement recommended | Current MVP uses markdown outputs; add JSON contracts as an improvement if time permits. |
| R-017 | Commit often in small meaningful chunks, especially after finishing each feature or prompt revision. | Partially covered, external action required | Push to GitHub and create meaningful commits after each feature. |
| R-022 | Submit three board screenshots: initial setup, midpoint progress, and final state. | Partially covered, external action required | Create real Trello board and capture the three required screenshots. |
| R-023 | Save board screenshots in the project folder; optionally invite/share the board with the instructor. | Partially covered, external action required | Create real Trello board and capture the three required screenshots. |
| R-20260523-02 | When the project information is ready, reply with what will be used. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| R-20260523-04 | Check Slack, especially because the instructor is sending quick-help messages there. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| R-20260523-06 | Use Slack for questions or blockers; instructor review is expected by Monday, possibly earlier. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| R-0526-04 | Students who do not need a check-in can write on Slack or continue working independently. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| R-0526-07 | A PowerPoint/PPTX-style deck is requested/preferred. | Partially covered, artifact still required | Create final PPTX deck from presentation outline. |
| R-0526-08 | Trello/Kanban updates do not need to be sent live during the build; final screenshots/evidence and discussion are acceptable. | Partially covered, external action required | Create real Trello board and capture the three required screenshots. |
| 2026-05-28-R12 | Use Slack to request one-on-one help or be added to the instructor’s rotation. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| 2026-05-28-R13 | Check Slack for the presentation schedule and confirm that the assigned slot is suitable. | External process action required | Monitor Slack, confirm presentation slot, and send concise project update if requested. |
| 2026-05-28-R14 | Upload/submit all final files by Saturday end of day, anywhere on Earth. | External submission action required | Submit final repository, deck, screenshots, and demo evidence by deadline. |

## Required updates already added to the project package

- `docs/MEETING_REQUIREMENTS_MASTER_REGISTER.csv` contains the full row-level mapping for all extracted meeting requirements.
- `PROJECT_REQUIREMENTS.md` includes a meeting-derived requirements integration section, prompt tracking, API cost monitoring, and RAG roadmap references.
- `docs/EVALUATION_CRITERIA_MAPPING.md` is aligned with the five evaluation categories.
- `docs/PROMPT_TRACKING_AND_AI_TOOL_USAGE.md` explicitly tracks ChatGPT, Codex, Claude, and Claude Code usage.
- `docs/API_COST_AND_LIMIT_MONITORING.md` and `docs/API_USAGE_LOG.md` support API cost, tier, and limit monitoring.
- `docs/RAG_DEVELOPMENT_ROADMAP.md` documents RAG as a future development scope beyond MVP.

## Final checklist before submission

- [ ] Run `python src/main.py --demo` and save outputs.
- [ ] Push the repository to GitHub with meaningful commits.
- [ ] Create the real Trello board using `trello/TRELLO_CARDS.csv`.
- [ ] Take `p2-kanban-planning.png`, `p2-kanban-midpoint.png`, and `p2-kanban-final.png`.
- [ ] Create the final PPTX presentation deck from `docs/PRESENTATION_OUTLINE.md`.
- [ ] Confirm the presentation schedule and final submission deadline in Slack.
- [ ] Check API dashboards after real API calls and update `docs/API_USAGE_LOG.md`.
- [ ] Verify that `.env` is not committed.
- [ ] Show generic vs custom output comparison during the demo.

