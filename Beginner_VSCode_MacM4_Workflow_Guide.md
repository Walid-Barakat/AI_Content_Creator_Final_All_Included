# Beginner Implementation Guide: ACFT0520 i@work Energy AI Content Studio

## Purpose

This guide explains how to run, understand, refactor, and demonstrate the **i@work Energy AI Content Studio** project in VS Code on a Mac M4 with macOS 26.5.

It covers:

- VS Code setup
- Python virtual environment
- project folders and files
- `.env` API key setup for OpenAI/Codex-related OpenAI API use and Anthropic
- markdown knowledge bases
- prompt engineering workflow
- coding and refactoring workflow
- full MVP demo
- optional RAG extras
- Streamlit interface
- notebook workflow
- evaluation evidence checklist

## 1. What this project is

The project is not only a chatbot. It is a Python-based AI content automation system.

It follows this workflow:

```text
Document -> Monitor -> Brief -> Publish -> Iterate
```

The system uses:

1. A primary company knowledge base for i@work.
2. A secondary research knowledge base for energy-sector context.
3. Prompt templates.
4. LLM API integration.
5. Generic vs custom output comparison.
6. Quality evaluation.
7. Optional RAG extensions.

## 2. What you need before starting

You need:

- Mac M4
- VS Code installed
- Python 3.10 or later
- Git installed
- The project ZIP file
- An Anthropic API key if using Claude API
- An OpenAI API key if using OpenAI API
- Codex access if using Codex as a coding assistant

You can still run the demo without real API calls by using demo mode.

## 3. Recommended VS Code extensions

Install these extensions in VS Code:

- Python
- Jupyter
- Pylance
- GitHub Pull Requests and Issues
- Markdown All in One
- YAML
- dotenv

Optional:

- Claude Code extension or terminal workflow
- Codex IDE integration if available in your setup

## 4. Open the project in VS Code

1. Download and unzip the project package.
2. Move the folder to a simple path, for example:

```bash
mkdir -p ~/Projects
mv ~/Downloads/ai-content-creator-full-scope-rag-extras ~/Projects/
cd ~/Projects/ai-content-creator-full-scope-rag-extras
code .
```

If `code .` does not work, open VS Code manually and choose:

```text
File -> Open Folder -> ai-content-creator-full-scope-rag-extras
```

## 5. Create the Python environment

In VS Code, open Terminal:

```text
Terminal -> New Terminal
```

Run:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the project has RAG and Streamlit extras, install:

```bash
pip install chromadb sentence-transformers streamlit
```

## 6. Configure API keys

Create `.env` from `.env.example`:

```bash
cp .env.example .env
```

Open `.env` and edit it:

```text
LLM_PROVIDER=anthropic
LLM_MODEL=claude-3-5-sonnet-20240620
ANTHROPIC_API_KEY=your-anthropic-key-here
OPENAI_API_KEY=your-openai-key-here
```

Important:

- Never commit `.env`.
- Keep `.env` listed inside `.gitignore`.
- Use demo mode when testing repeatedly.
- Save outputs to avoid repeated paid calls.

## 7. Understand the folder structure

```text
src/                         Python source code
knowledge_base/primary/      i@work company-specific markdown files
knowledge_base/secondary/    energy-sector research markdown files
templates/                   reusable prompt templates
outputs/                     generated briefs, posts, comparisons, logs
docs/                        architecture, API monitoring, RAG roadmap
config/vscode_agent.json     AI coding-agent rules
trello/                      Trello board setup and cards
demo/                        demo script
PROJECT_REQUIREMENTS.md      requirements, acceptance criteria, prompt log, change log
README.md                    setup and usage instructions
app.py                       optional Streamlit interface
```

## 8. Beginner workflow for coding

Use this order:

### Step 1: Read project requirements

Open:

```text
PROJECT_REQUIREMENTS.md
```

Check:

- MVP scope
- functional requirements
- acceptance criteria
- prompt tracking log
- change log
- RAG stretch scope

### Step 2: Review knowledge-base files

Open:

```text
knowledge_base/primary/
knowledge_base/secondary/
```

Check that all `.md` files are readable.

### Step 3: Run document ingestion

```bash
python src/main.py --stage ingest --demo
```

Expected result:

```text
primary_documents: ...
secondary_documents: ...
total_documents: ...
```

### Step 4: Run full demo

```bash
python src/main.py --demo
```

Expected outputs:

```text
outputs/briefs/
outputs/published/
outputs/comparisons/
outputs/evaluations/
```

### Step 5: Run one content task

```bash
python src/main.py --stage publish --content-type linkedin --topic "AI infrastructure energy strategy for data centres" --audience "data-centre developers, utilities, investors, and public-sector actors" --business-objective "Position i@work as a strategic advisor for AI infrastructure energy strategy."
```

### Step 6: Run evaluation

```bash
python src/main.py --stage evaluate --demo
```

## 9. Prompt engineering workflow

Each content prompt should include:

1. Role
2. Company context
3. Industry context
4. Task
5. Audience
6. Business objective
7. Tone
8. Anti-generic rules
9. Factual caution
10. Output structure
11. Human review checklist

Prompt templates are located in:

```text
src/prompt_templates.py
templates/
```

When improving prompts:

1. Modify template.
2. Run demo.
3. Compare output with generic baseline.
4. Score output using quality checker.
5. Add meaningful prompt change to `PROJECT_REQUIREMENTS.md`.

## 10. Refactoring workflow

Use this safe refactoring routine:

1. Run the existing code first.
2. Change one file only.
3. Run the same command again.
4. Check the output.
5. Commit only working changes.

Example:

```bash
python src/main.py --demo
git status
git add src/prompt_templates.py
git commit -m "Improve prompt template anti-generic rules"
```

## 11. Using Codex

Use Codex for targeted coding tasks, not uncontrolled full-project rewrites.

Good Codex prompts:

```text
Review src/document_processor.py and improve error handling without changing public function names.
```

```text
Add comments to src/content_pipeline.py for a beginner reader. Do not change behavior.
```

```text
Refactor src/quality_checker.py to make scoring rules clearer. Keep all existing output fields.
```

After Codex changes:

```bash
python src/main.py --demo
git diff
```

Only accept changes you understand.

## 12. Using Claude or Claude Code

Use Claude for review, reasoning, and alternative implementation suggestions.

Good Claude prompts:

```text
Review PROJECT_REQUIREMENTS.md and check whether every functional requirement has acceptance criteria, evidence, and a Trello mapping.
```

```text
Review the prompt templates for generic AI wording and suggest more energy-sector-specific phrasing.
```

```text
Review the RAG roadmap and identify which parts are MVP and which are stretch scope.
```

After Claude suggestions:

1. Apply changes manually or selectively.
2. Run the demo.
3. Update prompt tracking log.

## 13. API cost and limit monitoring

Before real API calls:

- Use demo mode first.
- Keep prompts short.
- Avoid unnecessary repeated full-pipeline calls.
- Save outputs.
- Check provider dashboard if available.
- Record meaningful API use in `docs/API_USAGE_LOG.md`.

Files to update:

```text
docs/API_COST_AND_LIMIT_MONITORING.md
docs/API_USAGE_LOG.md
PROJECT_REQUIREMENTS.md
```

## 14. Optional RAG workflow

RAG extends the MVP.

Basic RAG flow:

```text
Markdown -> chunks -> embeddings -> vector database -> retrieval -> prompt -> LLM
```

Recommended test order:

```bash
python src/main.py --demo
```

Then test RAG modules separately if available:

```bash
python -m src.rag_pipeline
```

If the package uses ChromaDB or sentence-transformers:

```bash
pip install chromadb sentence-transformers
```

Keep RAG as an extension, not a replacement for MVP.

## 15. Streamlit interface

Run:

```bash
streamlit run app.py
```

Use the interface to:

- select content type
- enter topic
- enter audience
- generate brief
- generate final content
- show quality score
- show RAG retrieval if implemented

## 16. Jupyter notebook use

Open:

```text
notebooks/AI_Content_Creator_Project_Demo.ipynb
```

Run cells from top to bottom.

The notebook demonstrates:

- environment check
- folder inspection
- markdown ingestion
- prompt construction
- demo generation
- quality evaluation
- generic vs custom comparison
- RAG roadmap checks
- deliverables checklist

## 17. GitHub submission workflow

Run:

```bash
git init
git add .
git commit -m "Initial full scope AI content creator project"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

Before pushing, check:

```bash
git status
cat .gitignore
```

Make sure `.env` is not staged.

## 18. Trello evidence

Create Trello board:

```text
ACFT0520 - Project 2 - i@work Energy AI Content Studio
```

Lists:

```text
Backlog
Ready
In Progress, WIP Limit 3
Review
Testing
Done
Change Log
```

Required screenshots:

```text
p2-kanban-planning.png
p2-kanban-midpoint.png
p2-kanban-final.png
```

## 19. Final demo script

Use this sequence:

```bash
python src/main.py --stage ingest --demo
python src/main.py --demo
streamlit run app.py
```

Show:

1. Knowledge-base files.
2. Markdown ingestion.
3. Content brief.
4. Final content.
5. Generic vs custom comparison.
6. Quality evaluation.
7. Prompt tracking log.
8. API monitoring docs.
9. RAG roadmap.
10. Trello screenshots.

## 20. Final checklist

- [ ] README complete
- [ ] PROJECT_REQUIREMENTS.md complete
- [ ] Prompt tracking includes ChatGPT, Codex, Claude, Claude Code
- [ ] API monitoring docs complete
- [ ] VS Code agent config complete
- [ ] Markdown knowledge bases complete
- [ ] Demo runs
- [ ] Outputs generated
- [ ] Generic vs custom comparison present
- [ ] Quality evaluation present
- [ ] RAG extras documented
- [ ] Streamlit app available
- [ ] Trello screenshots prepared
- [ ] GitHub repository pushed
- [ ] Presentation ready
