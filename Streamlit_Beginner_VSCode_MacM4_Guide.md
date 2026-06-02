# Complete Beginner Guide: Streamlit Web App for the i@work Energy AI Content Studio

## 1. What you are building

You are building **Option B: Streamlit web app** for the AI Content Creator project.

The app is better for presentation because it gives your evaluator a visible interface instead of only terminal output.

The Streamlit app has these pages:

1. Content request form
2. Generated content
3. Quality checker
4. Generic vs custom comparison
5. Source and rationale display
6. Final deliverables checklist

The app supports the required project workflow:

```text
Document -> Monitor -> Brief -> Publish -> Iterate
```

It also supports the project evaluation criteria by showing:

- markdown knowledge-base use
- content generation
- prompt engineering
- uniqueness evidence
- quality evaluation
- source/rationale display
- final deliverables tracking
- screenshot evidence

## 2. Where this app fits inside the project

Your main project folder should look like this:

```text
ai-content-creator-full-scope-rag-extras/
├── app.py
├── src/
├── knowledge_base/
│   ├── primary/
│   └── secondary/
├── templates/
├── outputs/
│   ├── briefs/
│   ├── published/
│   ├── comparisons/
│   ├── evaluations/
│   ├── retrieval_logs/
│   └── screenshots/
├── docs/
├── trello/
├── demo/
├── config/
├── PROJECT_REQUIREMENTS.md
├── README.md
├── requirements.txt
├── .env.example
├── .env
└── .gitignore
```

`app.py` must be placed in the **root folder**, beside `README.md` and `PROJECT_REQUIREMENTS.md`.

## 3. Beginner setup on Mac M4 with macOS 26.5

### Step 1: Open the project folder

Open VS Code.

Choose:

```text
File -> Open Folder
```

Select:

```text
ai-content-creator-full-scope-rag-extras
```

### Step 2: Open a terminal in VS Code

Choose:

```text
Terminal -> New Terminal
```

Your terminal path should end with the project folder name.

Check with:

```bash
pwd
```

Expected example:

```text
/Users/yourname/Projects/ai-content-creator-full-scope-rag-extras
```

### Step 3: Create the virtual environment

Run:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

You should see something like:

```text
(venv)
```

at the start of the terminal line.

### Step 4: Install dependencies

Run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install streamlit anthropic openai python-dotenv
```

If you want the RAG extras too, run:

```bash
pip install chromadb sentence-transformers
```

### Step 5: Create the `.env` file

Run:

```bash
cp .env.example .env
```

Open `.env` in VS Code and add your keys:

```text
LLM_PROVIDER=anthropic
LLM_MODEL=claude-3-5-sonnet-20240620
ANTHROPIC_API_KEY=your-anthropic-key-here
OPENAI_API_KEY=your-openai-key-here
```

Important:

- Do not share `.env`.
- Do not commit `.env` to GitHub.
- Keep `.env` inside `.gitignore`.

## 4. Run the Streamlit app

From the VS Code terminal:

```bash
streamlit run app.py
```

A browser window should open.

If it does not open automatically, the terminal will show a local URL such as:

```text
http://localhost:8501
```

Copy and paste that into Safari or Chrome.

## 5. What each Streamlit page does

### Page 1: Content request form

This is where you enter the content task.

Use this example:

```text
Content type: LinkedIn post
Topic: AI infrastructure energy strategy for data centres
Audience: data-centre developers, utilities, investors, and public-sector actors
Business objective: Position i@work as a strategic advisor at the intersection of AI growth and energy-system planning.
Tone: Strategic and expert
```

Click:

```text
Generate brief and content
```

This page fulfils:

- content request input
- audience definition
- business objective definition
- prompt engineering input structure

### Page 2: Generated content

This page shows:

- content brief
- final generated content
- download button

This page fulfils:

- brief generation
- publish-ready output
- sample generated output evidence

### Page 3: Quality checker

This page scores the content against:

- brand fit
- industry relevance
- audience fit
- originality
- factual caution
- business value
- clarity
- publication readiness

This page fulfils:

- quality evaluation table
- human review checklist
- anti-AI-slop strategy

### Page 4: Generic vs custom comparison

This page compares:

- generic baseline content
- custom i@work output

This page fulfils:

- uniqueness evidence
- differentiation from generic ChatGPT
- brand alignment
- contextual relevance

### Page 5: Source and rationale display

This page shows:

- primary knowledge-base files used
- secondary research-layer files used
- why the selected sources matter
- rationale for generated output

This page fulfils:

- two knowledge-base evidence
- source/rationale display
- context-based generation proof

### Page 6: Final deliverables checklist

This page shows the full final deliverables:

1. Project report
2. System workflow diagram
3. Company knowledge base
4. Industry knowledge base
5. Prompt library
6. Prototype script or app
7. Sample generated outputs
8. Generic vs custom comparison
9. Quality evaluation table
10. Screenshots of the working system
11. Trello board evidence
12. Final reflection and next-step roadmap

This page fulfils:

- final submission tracking
- evaluation readiness
- presentation checklist

## 6. Screenshots you need from the Streamlit app

Run the app:

```bash
streamlit run app.py
```

Use:

```text
Shift + Command + 5
```

Take screenshots of:

```text
outputs/screenshots/streamlit_01_content_request_form.png
outputs/screenshots/streamlit_02_generated_content.png
outputs/screenshots/streamlit_03_quality_checker.png
outputs/screenshots/streamlit_04_generic_vs_custom.png
outputs/screenshots/streamlit_05_source_rationale.png
outputs/screenshots/streamlit_06_deliverables_checklist.png
```

These screenshots support the final deliverables and presentation.

## 7. Coding workflow for a beginner

### Step 1: Run the app before editing

Always start by confirming the app works:

```bash
streamlit run app.py
```

### Step 2: Change only one small thing

Example:

- change page title
- improve a label
- improve one scoring rule
- add one help text
- adjust one output field

### Step 3: Save the file

Press:

```text
Command + S
```

### Step 4: Check the browser

Streamlit usually reloads automatically.

If it does not, stop and restart:

```text
Control + C
streamlit run app.py
```

### Step 5: Commit the change

```bash
git add app.py
git commit -m "Improve Streamlit content request form"
```

## 8. Prompt engineering workflow inside the app

The Streamlit app collects the prompt inputs:

- content type
- topic
- audience
- business objective
- tone
- RAG mode if available

These inputs should be used to build a structured prompt.

A strong prompt should contain:

```text
Role:
You are the i@work Energy AI Content Studio.

Company context:
Use i@work positioning around Energy AI Transformation and AI Infrastructure Energy Strategy.

Industry context:
Use energy-sector context from the secondary research layer.

Task:
Generate the selected content type.

Audience:
Use the selected audience.

Business objective:
Use the selected objective.

Anti-generic rules:
Avoid vague AI hype, unsupported statistics, invented regulations, and repetitive AI language.

Output:
Return a brief, final content, quality rationale, and source rationale.
```

## 9. How to refactor the Streamlit app safely

Refactoring means improving the code structure without changing what the app does.

### Beginner-safe refactoring order

1. Move repeated text into helper functions.
2. Move scoring rules into `score_content()`.
3. Move source display into `source_rationale()`.
4. Move saving logic into `save_output()`.
5. Keep page names the same.
6. Run after every change.

### Do not do this as a beginner

Do not rewrite the whole app at once.

Do not delete working functions.

Do not connect paid APIs before demo mode works.

Do not remove quality checker or comparison pages.

## 10. Using Codex for coding support

Use Codex for small, targeted tasks.

Good Codex prompts:

```text
In app.py, improve the Quality Checker page by adding short explanations for each score. Do not change the page names or session_state keys.
```

```text
Refactor app.py so repeated output-saving logic uses a single helper function. Keep the Streamlit interface unchanged.
```

```text
Add beginner-friendly comments to app.py. Do not change behavior.
```

Bad Codex prompt:

```text
Rewrite the whole project.
```

After Codex edits, always run:

```bash
streamlit run app.py
```

Then check:

```bash
git diff
```

Only keep changes you understand.

## 11. Using Claude or Claude Code for review

Use Claude for review and reasoning.

Good Claude prompts:

```text
Review my Streamlit app against these required pages: content request form, generated content, quality checker, generic vs custom comparison, source and rationale display. Identify missing evaluation evidence.
```

```text
Review the final deliverables checklist and tell me if it maps to the project evaluation criteria.
```

```text
Suggest improvements to the Streamlit app for presentation clarity without adding complex new features.
```

If using Claude Code in VS Code, keep it targeted:

```text
Inspect app.py and docs/FINAL_DELIVERABLES_CHECKLIST.md. Suggest small changes to improve evaluation traceability. Do not modify files unless I confirm.
```

## 12. API key and cost control

For the Streamlit demo, use demo generation first.

Only connect real Anthropic or OpenAI API calls after:

- app works in demo mode
- prompt templates are stable
- output folders are working
- `.env` is configured
- `.env` is ignored by Git

Cost-control rules:

1. Use demo mode for repeated testing.
2. Use real API calls only for final sample outputs.
3. Save outputs under `outputs/`.
4. Do not regenerate the same content repeatedly.
5. Record meaningful API calls in `docs/API_USAGE_LOG.md`.
6. Check Anthropic and OpenAI dashboards if available.

## 13. How to connect Anthropic later

The Streamlit app currently uses demo generation for safety.

To connect Anthropic, create or use a function like this inside your LLM integration module:

```python
from anthropic import Anthropic
import os

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

message = client.messages.create(
    model=os.getenv("LLM_MODEL", "claude-3-5-sonnet-20240620"),
    max_tokens=1200,
    messages=[
        {"role": "user", "content": prompt}
    ]
)

text = message.content[0].text
```

Do not paste your real API key into the code.

## 14. How to create the notebook evidence

Open the provided notebook:

```text
Streamlit_App_Project_Demo.ipynb
```

Run it from top to bottom.

The notebook demonstrates:

- folder checks
- knowledge-base inspection
- Streamlit app file check
- final deliverables file check
- quality scoring logic
- generic vs custom comparison
- screenshot checklist
- terminal commands

## 15. Final presentation demo sequence

Use this order:

1. Show VS Code project structure.
2. Show `PROJECT_REQUIREMENTS.md`.
3. Show `knowledge_base/primary/`.
4. Show `knowledge_base/secondary/`.
5. Run:

```bash
streamlit run app.py
```

6. Show Page 1: Content request form.
7. Generate content.
8. Show Page 2: Generated content.
9. Show Page 3: Quality checker.
10. Show Page 4: Generic vs custom comparison.
11. Show Page 5: Source and rationale display.
12. Show Page 6: Final deliverables checklist.
13. Show Trello screenshots.
14. Show final roadmap.

## 16. What to say during the demo

Use this short explanation:

```text
This Streamlit app demonstrates the full AI Content Creator workflow. The user defines a content request, the system generates a content brief and final output using company and industry context, then evaluates the result for brand fit, industry relevance, originality, factual caution, business value, and publication readiness. The generic-vs-custom page proves that the output is differentiated from generic ChatGPT content. The source and rationale page shows how the primary and secondary knowledge bases support the output.
```

## 17. Final check before submission

Confirm:

```text
README.md exists
PROJECT_REQUIREMENTS.md exists
app.py runs
knowledge_base/primary has markdown files
knowledge_base/secondary has markdown files
outputs/published has generated content
outputs/comparisons has comparison evidence
outputs/evaluations has quality table
outputs/screenshots has Streamlit screenshots
trello folder has board evidence
docs folder has project report, workflow diagram, and roadmap
```

Then commit:

```bash
git add .
git commit -m "Add Streamlit app demo and final deliverables evidence"
git push
```
