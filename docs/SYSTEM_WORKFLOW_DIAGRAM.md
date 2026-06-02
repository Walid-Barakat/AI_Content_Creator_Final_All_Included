# System Workflow Diagram

## Core MVP workflow

```mermaid
flowchart LR
    A[User content request] --> B[Document ingestion]
    B --> C[Primary knowledge base]
    B --> D[Secondary research layer]
    C --> E[Prompt context assembly]
    D --> E
    E --> F[Content brief generation]
    F --> G[Final content generation]
    G --> H[Quality checker]
    H --> I[Generic vs custom comparison]
    I --> J[Human review]
    J --> K[Final output]
```

## Required project workflow

```text
Document -> Monitor -> Brief -> Publish -> Iterate
```

## Streamlit presentation workflow

```mermaid
flowchart TD
    A[Content request form] --> B[Generated content]
    B --> C[Quality checker]
    C --> D[Generic vs custom comparison]
    D --> E[Source and rationale display]
    E --> F[Final deliverables checklist]
```

## Future RAG workflow

```mermaid
flowchart LR
    A[Markdown files] --> B[Chunking]
    B --> C[Embeddings]
    C --> D[Vector database]
    D --> E[Semantic retrieval]
    E --> F[Prompt assembly]
    F --> G[LLM generation]
    G --> H[Source-aware output]
    H --> I[Human review]
```
