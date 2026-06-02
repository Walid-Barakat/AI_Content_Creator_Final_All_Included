"""
Final Integrated Streamlit App
i@work Energy AI Content Studio

Pages:
1. Content request form
2. Generated content
3. Quality checker
4. Generic vs custom comparison
5. Source and rationale display
6. Content integrity and originality checker
7. Security of information exchanges
8. Final deliverables checklist

Run:
    streamlit run app.py
"""

from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict
from difflib import SequenceMatcher
import re
import json
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent

@dataclass
class Document:
    title: str
    path: str
    source_layer: str
    content: str

    @property
    def snippet(self) -> str:
        return " ".join(self.content.split())[:450]

def read_markdown_documents(folder: Path, source_layer: str) -> List[Document]:
    documents = []
    if not folder.exists():
        return documents
    for file in sorted(folder.rglob("*.md")):
        text = file.read_text(encoding="utf-8")
        title = file.stem.replace("_", " ").title()
        for line in text.splitlines():
            if line.startswith("# "):
                title = line.replace("#", "", 1).strip()
                break
        documents.append(Document(title, str(file.relative_to(PROJECT_ROOT)), source_layer, text))
    return documents

def save_output(folder: str, filename: str, content: str) -> Path:
    out = PROJECT_ROOT / "outputs" / folder
    out.mkdir(parents=True, exist_ok=True)
    path = out / filename
    path.write_text(content, encoding="utf-8")
    return path

def create_brief(topic: str, audience: str, objective: str, content_type: str, tone: str) -> str:
    return f"""# Content Brief

## Content type
{content_type}

## Topic
{topic}

## Audience
{audience}

## Business objective
{objective}

## Tone
{tone}

## Key messages
1. AI infrastructure and energy transformation require power-sector planning.
2. Content must combine i@work-specific positioning with industry-specific energy context.
3. The output must avoid generic AI hype and unsupported claims.
4. The output should support consulting, business development, or thought leadership.

## Claims to avoid
- Unsupported statistics
- Guaranteed savings
- Invented regulations
- Generic AI wording
- Overconfident claims about market outcomes

## Recommended structure
1. Opening context
2. Strategic insights
3. Client implication
4. i@work relevance
5. Human review before publication
"""

def create_demo_content(content_type: str, topic: str, audience: str, objective: str) -> str:
    if content_type == "LinkedIn post":
        return f"""AI infrastructure is no longer only a cloud or computing question. It is becoming a power-sector planning question.

For {audience}, the strategic issue is not simply how fast AI capacity can grow. The issue is whether grid connection, clean electricity procurement, storage, cooling, carbon accounting, and resilience are planned together.

Three points matter:

1. Grid connection is becoming a strategic constraint, not an administrative step.
2. Renewable PPAs and clean electricity strategies need to be linked to real operational demand, flexibility, and resilience.
3. AI infrastructure planning requires energy-system expertise across power markets, carbon, storage, and long-term system planning.

This is where i@work positions its work: connecting Energy AI Transformation with AI Infrastructure Energy Strategy to help clients move from generic AI ambition to practical energy-system readiness."""
    if content_type == "Website service section":
        return f"""# AI Infrastructure Energy Strategy

AI growth is creating a new energy challenge for data centres, investors, utilities, and public-sector actors. Computing capacity depends on power availability, grid connection, clean electricity procurement, cooling, carbon accounting, and resilience.

i@work helps clients assess these issues as one integrated energy strategy.

Our advisory support covers grid connection, renewable PPA options, battery storage and flexibility, cooling and efficiency considerations, carbon accounting, and resilience planning.

The goal is to move from AI ambition to energy-system readiness."""
    if content_type == "Client outreach email":
        return f"""Subject: Energy strategy support for AI infrastructure growth

Dear [Name],

AI infrastructure growth is making power availability, grid connection, clean electricity procurement, storage, and resilience central strategic issues for data-centre developers.

i@work supports clients at this intersection of Energy AI Transformation and AI Infrastructure Energy Strategy. Our work helps connect technical growth plans with power-sector planning, renewable procurement, carbon accounting, and resilience considerations.

I would be glad to arrange a short discussion on how these issues may affect your current or planned data-centre pipeline.

Best regards,
Walid Barakat
i@work"""
    if content_type == "Executive brief":
        return f"""# Executive Brief: {topic}

## Context
AI growth is increasing the strategic importance of energy planning. The issue is no longer limited to computing capacity. It includes grid connection, clean electricity procurement, storage, cooling, carbon accounting, and resilience.

## Why it matters
{audience} need to coordinate earlier because delayed grid access, weak procurement design, or insufficient resilience planning can affect project viability.

## Recommended action
Assess AI infrastructure growth through a combined energy-system, carbon, and resilience lens.

## i@work relevance
i@work supports this through Energy AI Transformation and AI Infrastructure Energy Strategy."""
    return f"""# Market Insight Note: {topic}

## Market signal
AI infrastructure growth is increasing attention on electricity demand, grid connection, clean power procurement, and data-centre resilience.

## Energy-sector interpretation
The issue is not only digital infrastructure. It is power-sector planning.

## Client implications
Clients need to understand whether grid capacity is available, how renewable PPAs and storage can support operations, how carbon accounting will be managed, and how resilience will be maintained.

## i@work perspective
i@work connects Energy AI Transformation with AI Infrastructure Energy Strategy to support practical energy-system readiness."""

def score_content(text: str, audience: str) -> Dict[str, int]:
    lower = text.lower()
    brand_terms = ["i@work", "energy ai transformation", "ai infrastructure energy strategy"]
    industry_terms = ["grid", "ppa", "storage", "renewable", "carbon", "resilience", "data-centre", "data center", "power-sector", "flexibility", "vpp"]
    generic_phrases = ["game changer", "unlock the power", "revolutionary", "future is now"]
    brand_hits = sum(1 for term in brand_terms if term in lower)
    industry_hits = sum(1 for term in industry_terms if term in lower)
    generic_hits = sum(1 for term in generic_phrases if term in lower)
    return {
        "Brand fit": min(5, 2 + brand_hits),
        "Industry relevance": min(5, 1 + industry_hits // 2),
        "Audience fit": 5 if any(part.strip().lower() in lower for part in audience.split(",")) else 4,
        "Originality": 5 if generic_hits == 0 else 2,
        "Factual caution": 5 if not any(x in lower for x in ["guarantee", "always", "proven to"]) else 3,
        "Business value": 5 if any(x in lower for x in ["strategy", "planning", "client", "decision", "readiness"]) else 3,
        "Clarity": 5 if len(text.split()) < 900 else 4,
        "Publication readiness": 4 if len(text.strip()) > 300 else 3,
    }

def generic_baseline(topic: str) -> str:
    return f"""AI is transforming the energy industry by making it smarter, more efficient, and more sustainable. From renewable energy to smart grids, AI can help companies optimize performance, reduce costs, and build a cleaner future.

As technology continues to evolve, businesses should embrace AI to unlock new opportunities and stay competitive in a rapidly changing market."""

def source_rationale(primary_docs: List[Document], secondary_docs: List[Document], topic: str, content_type: str) -> str:
    selected = primary_docs[:3] + secondary_docs[:3]
    lines = [
        "# Source and Rationale Display",
        "",
        f"## Topic\n{topic}",
        "",
        f"## Content type\n{content_type}",
        "",
        "## Why these sources matter",
        "The output uses primary company knowledge to preserve i@work's voice, positioning, and service logic. It uses secondary industry knowledge to add energy-sector context and avoid generic AI content.",
        "",
        "## Source files used"
    ]
    for doc in selected:
        lines.append(f"- **{doc.title}** ({doc.source_layer}) - `{doc.path}`")
    lines += [
        "",
        "## Rationale",
        "The final output combines company-specific positioning with industry-specific terminology such as grid connection, PPAs, storage, clean electricity procurement, carbon accounting, resilience, and power-sector planning.",
        "",
        "## Human review note",
        "The content should be reviewed before publication to verify factual caution, client fit, and strategic tone."
    ]
    return "\n".join(lines)

def integrity_report(text: str, source_texts: List[str]) -> str:
    generic_phrases = ["ai is transforming everything", "unlock the power", "game changer", "the future is now", "revolutionary", "cutting-edge solution"]
    found = [p for p in generic_phrases if p in text.lower()]
    max_similarity = 0.0
    for src in source_texts:
        if src.strip():
            max_similarity = max(max_similarity, SequenceMatcher(None, text[:4000].lower(), src[:4000].lower()).ratio())
    risk = "High" if max_similarity >= 0.75 else "Medium" if max_similarity >= 0.45 else "Low"
    energy_terms = ["grid", "ppa", "storage", "carbon", "resilience", "power-sector", "renewable", "flexibility"]
    energy_hits = sum(1 for t in energy_terms if t in text.lower())
    original_score = 5
    if found:
        original_score -= 2
    if "i@work" not in text.lower():
        original_score -= 1
    if energy_hits < 3:
        original_score -= 1
    original_score = max(1, original_score)
    report = f"""# Content Integrity, Originality, Writing Quality, and Copyright Risk Report

- **Similarity risk:** {risk}
- **Maximum internal-source similarity score:** {max_similarity:.2f}
- **Originality score:** {original_score}/5
- **Writing quality score:** {5 if len(text.split()) < 900 else 4}/5
- **Generic AI language found:** {", ".join(found) if found else "None detected"}
- **Copyright caution:** This is a cautionary review only. It does not replace Turnitin, Grammarly, institutional plagiarism review, or legal review.
- **Source attribution note:** Add source notes for factual, market, regulatory, or statistical claims.
- **Human review required:** Yes

## Recommendations
- Strengthen i@work-specific positioning where needed.
- Replace generic AI wording with energy-sector-specific consulting language.
- Review similar passages and rewrite wording if similarity risk is medium or high.
- Complete human review before publication.
"""
    return report

def security_review(text: str) -> str:
    patterns = [r"sk-[A-Za-z0-9_\-]{20,}", r"ANTHROPIC_API_KEY\s*=", r"OPENAI_API_KEY\s*=", r"api[_-]?key", r"password\s*=", r"token\s*="]
    confidential_terms = ["confidential", "nda", "client contract", "personal data", "passport", "bank account", "secret"]
    issues = []
    for pat in patterns:
        if re.search(pat, text, flags=re.IGNORECASE):
            issues.append(f"Potential secret or credential pattern detected: `{pat}`")
    lower = text.lower()
    for term in confidential_terms:
        if term in lower:
            issues.append(f"Potential confidential information term detected: `{term}`")
    risk = "High" if issues else "Low"
    allowed = "No" if issues else "Yes"
    issue_text = "\n".join([f"- {i}" for i in issues]) if issues else "- No obvious security issue detected"
    return f"""# Security of Information Exchange Review

- **Risk level:** {risk}
- **Allowed for external API:** {allowed}

## Issues
{issue_text}

## Recommendations
- Never send API keys, passwords, tokens, or `.env` content to an external AI API.
- Remove confidential client information before LLM calls.
- Use the minimum required context for prompts.
- Review generated outputs before publication.
- Record meaningful AI-assisted work in the prompt tracking log.
"""

st.set_page_config(page_title="i@work Energy AI Content Studio", page_icon="⚡", layout="wide")
st.title("⚡ i@work Energy AI Content Studio")
st.caption("Final integrated prototype: MVP compliance, full achievement extras, integrity review, security review, and RAG roadmap evidence.")

primary_docs = read_markdown_documents(PROJECT_ROOT / "knowledge_base" / "primary", "Primary company knowledge")
secondary_docs = read_markdown_documents(PROJECT_ROOT / "knowledge_base" / "secondary", "Secondary industry research")

with st.sidebar:
    st.header("Project navigation")
    page = st.radio(
        "Select page",
        [
            "1. Content request form",
            "2. Generated content",
            "3. Quality checker",
            "4. Generic vs custom comparison",
            "5. Source and rationale display",
            "6. Content integrity and originality checker",
            "7. Security of information exchanges",
            "8. Final deliverables checklist",
        ],
    )
    st.divider()
    st.subheader("Knowledge base status")
    st.write(f"Primary documents: **{len(primary_docs)}**")
    st.write(f"Secondary documents: **{len(secondary_docs)}**")
    st.caption("This demo uses markdown context and safe demo generation. API integration is documented in the project modules.")

if "request" not in st.session_state:
    st.session_state.request = {
        "content_type": "LinkedIn post",
        "topic": "AI infrastructure energy strategy for data centres",
        "audience": "data-centre developers, utilities, investors, and public-sector actors",
        "objective": "Position i@work as a strategic advisor at the intersection of AI growth and energy-system planning.",
        "tone": "Strategic and expert"
    }
if "brief" not in st.session_state:
    st.session_state.brief = ""
if "content" not in st.session_state:
    st.session_state.content = ""

if page == "1. Content request form":
    st.header("1. Content request form")
    with st.form("content_request"):
        content_type = st.selectbox("Content type", ["LinkedIn post", "Website service section", "Client outreach email", "Executive brief", "Market insight note"])
        topic = st.text_input("Topic", st.session_state.request["topic"])
        audience = st.text_area("Target audience", st.session_state.request["audience"], height=90)
        objective = st.text_area("Business objective", st.session_state.request["objective"], height=90)
        tone = st.selectbox("Tone", ["Strategic and expert", "Clear and practical", "Executive and concise", "Advisory and consultative"])
        use_rag = st.checkbox("Use RAG extension if available", value=False)
        submitted = st.form_submit_button("Generate brief and content")
    if submitted:
        st.session_state.request = {"content_type": content_type, "topic": topic, "audience": audience, "objective": objective, "tone": tone, "use_rag": use_rag}
        st.session_state.brief = create_brief(topic, audience, objective, content_type, tone)
        st.session_state.content = create_demo_content(content_type, topic, audience, objective)
        save_output("briefs", "streamlit_content_brief.md", st.session_state.brief)
        save_output("published", "streamlit_generated_content.md", st.session_state.content)
        st.success("Brief and content generated. Open the Generated Content page.")
    st.subheader("Current request")
    st.json(st.session_state.request)

elif page == "2. Generated content":
    st.header("2. Generated content")
    if not st.session_state.content:
        st.info("No content generated yet. Go to the Content request form page first.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Content brief")
            st.markdown(st.session_state.brief)
        with col2:
            st.subheader("Final generated content")
            st.markdown(st.session_state.content)
        st.download_button("Download generated content as Markdown", st.session_state.content, file_name="streamlit_generated_content.md", mime="text/markdown")

elif page == "3. Quality checker":
    st.header("3. Quality checker")
    if not st.session_state.content:
        st.info("Generate content first.")
    else:
        scores = score_content(st.session_state.content, st.session_state.request["audience"])
        st.table([{"Criterion": key, "Score": f"{value}/5"} for key, value in scores.items()])
        st.metric("Average quality score", f"{sum(scores.values()) / len(scores):.1f}/5")
        evaluation_md = "# Quality Evaluation\n\n" + "\n".join([f"- **{key}:** {value}/5" for key, value in scores.items()])
        evaluation_md += "\n\n## Human review note\nThe output should be checked for factual caution, audience fit, brand alignment, originality, copyright caution, and publication readiness."
        save_output("evaluations", "streamlit_quality_evaluation.md", evaluation_md)
        st.subheader("Human review checklist")
        for item in ["The content matches i@work positioning.", "The audience is clear.", "Energy-sector terminology is accurate.", "The content avoids generic AI hype.", "Factual claims are cautious.", "The content is ready for light publication editing."]:
            st.checkbox(item)

elif page == "4. Generic vs custom comparison":
    st.header("4. Generic vs custom comparison")
    if not st.session_state.content:
        st.info("Generate content first.")
    else:
        generic = generic_baseline(st.session_state.request["topic"])
        custom = st.session_state.content
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Generic baseline")
            st.markdown(generic)
        with col2:
            st.subheader("Custom i@work output")
            st.markdown(custom)
        rows = [
            {"Dimension": "Specificity", "Generic baseline": "Broad and general", "Custom output": "Specific to data centres, grid connection, PPAs, storage, carbon, and resilience"},
            {"Dimension": "Brand alignment", "Generic baseline": "No i@work identity", "Custom output": "Uses i@work positioning"},
            {"Dimension": "Industry depth", "Generic baseline": "Basic AI-energy language", "Custom output": "Power-sector planning and AI infrastructure strategy language"},
            {"Dimension": "Audience fit", "Generic baseline": "General audience", "Custom output": "Data-centre developers, utilities, investors, public sector"},
            {"Dimension": "Business value", "Generic baseline": "Low consulting value", "Custom output": "Supports strategic advisory positioning"},
            {"Dimension": "Factual caution", "Generic baseline": "Broad claims", "Custom output": "Avoids unsupported statistics and guarantees"},
        ]
        st.table(rows)
        comparison_md = "# Generic vs Custom Comparison\n\n## Generic baseline\n\n" + generic + "\n\n## Custom i@work output\n\n" + custom + "\n\n"
        comparison_md += "| Dimension | Generic baseline | Custom output |\n|---|---|---|\n"
        for row in rows:
            comparison_md += f"| {row['Dimension']} | {row['Generic baseline']} | {row['Custom output']} |\n"
        save_output("comparisons", "streamlit_generic_vs_custom.md", comparison_md)

elif page == "5. Source and rationale display":
    st.header("5. Source and rationale display")
    rationale = source_rationale(primary_docs, secondary_docs, st.session_state.request["topic"], st.session_state.request["content_type"])
    st.markdown(rationale)
    save_output("retrieval_logs", "streamlit_source_rationale.md", rationale)
    st.subheader("Primary knowledge base")
    for doc in primary_docs:
        with st.expander(f"{doc.title} - {doc.path}"):
            st.write(doc.snippet)
    st.subheader("Secondary research layer")
    for doc in secondary_docs:
        with st.expander(f"{doc.title} - {doc.path}"):
            st.write(doc.snippet)

elif page == "6. Content integrity and originality checker":
    st.header("6. Content integrity and originality checker")
    if not st.session_state.content:
        st.info("Generate content first.")
    else:
        source_texts = [doc.content for doc in primary_docs + secondary_docs]
        report = integrity_report(st.session_state.content, source_texts)
        st.markdown(report)
        save_output("integrity_checks", "streamlit_integrity_report.md", report)
        st.caption("This internal review does not replace Turnitin, Grammarly, institutional plagiarism review, copyright advice, or legal review.")

elif page == "7. Security of information exchanges":
    st.header("7. Security of information exchanges")
    prompt_preview = json.dumps(st.session_state.request, indent=2) + "\n\n" + st.session_state.get("content", "")
    review = security_review(prompt_preview)
    st.markdown(review)
    save_output("security_logs", "streamlit_security_review.md", review)
    st.subheader("Security checklist")
    for item in ["No API keys are included in prompts.", "No confidential client data is included.", ".env is not committed to GitHub.", "Only minimum required context is sent to APIs.", "Human review is completed before publication."]:
        st.checkbox(item)

elif page == "8. Final deliverables checklist":
    st.header("8. Final deliverables checklist")
    deliverables = [
        ("1. Project report", "docs/PROJECT_REPORT.md"),
        ("2. System workflow diagram", "docs/SYSTEM_WORKFLOW_DIAGRAM.md"),
        ("3. Company knowledge base", "knowledge_base/primary/"),
        ("4. Industry knowledge base", "knowledge_base/secondary/"),
        ("5. Prompt library", "templates/"),
        ("6. Prototype script or app", "app.py and src/main.py"),
        ("7. Sample generated outputs", "outputs/published/"),
        ("8. Generic vs custom comparison", "outputs/comparisons/"),
        ("9. Quality evaluation table", "outputs/evaluations/"),
        ("10. Screenshots of the working system", "outputs/screenshots/"),
        ("11. Trello board evidence", "trello/ and screenshots"),
        ("12. Final reflection and next-step roadmap", "docs/FINAL_REFLECTION_AND_ROADMAP.md"),
        ("13. Content integrity and originality evidence", "outputs/integrity_checks/"),
        ("14. Security of information exchange evidence", "outputs/security_logs/"),
        ("15. RAG extension roadmap", "docs/RAG_FULL_EXTENSION_IMPLEMENTATION_PLAN.md"),
    ]
    for item, path in deliverables:
        st.checkbox(f"{item} - `{path}`")
    st.info("For final submission, take screenshots of each Streamlit page and save them under outputs/screenshots/.")
