# Full RAG Extension Implementation Plan

## Purpose

The MVP uses markdown-based context injection. This demonstrates the basic RAG concept by feeding external knowledge into prompts.

The full RAG extension upgrades the system to dynamic retrieval.

## Current MVP approach

```text
Markdown files -> selected context -> prompt template -> LLM output
```

## Full RAG approach

```text
Markdown files -> chunking -> embeddings -> vector database -> semantic retrieval -> prompt assembly -> LLM output -> source-aware review
```

## RAG phases

### Phase 1: Advanced markdown retrieval

- extract sections by headings
- select documents by topic keywords
- add source labels
- limit prompt context size
- save retrieval logs

### Phase 2: Chunking and embeddings

- split markdown into chunks
- create chunk metadata
- generate embeddings
- save embedding index

### Phase 3: Vector database

- use local ChromaDB or FAISS
- rebuild index from approved markdown documents
- retrieve top-k chunks for a content request

### Phase 4: RAG prompt assembly

- combine company context, retrieved chunks, prompt template, and task request
- include source-aware notes
- prevent unsupported claims

### Phase 5: RAG evaluation

- log retrieved chunks
- evaluate retrieval relevance
- compare RAG output with non-RAG output
- human review retrieved sources

## Why RAG is stretch scope

Full RAG is beyond the MVP because the required project scope focuses on markdown processing and LLM API integration. The RAG extension is documented as advanced AI consulting and integration development.
