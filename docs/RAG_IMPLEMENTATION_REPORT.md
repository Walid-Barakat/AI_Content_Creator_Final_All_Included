# RAG Implementation Report

## Purpose

This report documents the advanced RAG extension beyond the required MVP.

The MVP uses markdown-based context injection. The RAG extension adds chunking, embeddings, vector storage, semantic retrieval, retrieval logs, and source-aware generation.

## Architecture

Markdown files -> chunking -> embeddings -> vector database -> semantic retrieval -> prompt assembly -> LLM generation -> source-aware review

## New modules

| Module | Purpose |
|---|---|
| `src/chunker.py` | Splits markdown into retrievable chunks |
| `src/embedding_service.py` | Generates local or fallback embeddings |
| `src/vector_store.py` | Stores and queries vectors through ChromaDB or fallback memory store |
| `src/retriever.py` | Rebuilds the index and retrieves relevant chunks |
| `src/rag_pipeline.py` | Generates content using retrieved chunks |
| `src/source_validator.py` | Supports human-reviewed source approval |

## RAG mode commands

The current project keeps RAG as an advanced extension. Use the Streamlit interface to test RAG mode:

```bash
streamlit run app.py
```

Or use the RAG modules directly from Python.

## Why this is beyond MVP

The official MVP focuses on markdown processing and LLM API integration. Full RAG is included here as an extra development layer to demonstrate advanced AI consulting and integration capacity.
