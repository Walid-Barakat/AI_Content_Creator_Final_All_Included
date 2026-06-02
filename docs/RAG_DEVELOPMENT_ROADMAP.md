# RAG Development Roadmap

## Future Development Scope: RAG-Enabled AI Consulting and Integration Layer

The current MVP introduces the core concept behind Retrieval-Augmented Generation by using markdown documents as controlled context for LLM prompts. This allows the system to generate content based on i@work's company-specific knowledge and energy-sector research without implementing a full RAG architecture.

A future development version will extend this approach into a full RAG-enabled knowledge layer. This will include document chunking, embeddings, vector database storage, semantic retrieval, source-aware prompt assembly, retrieval logging, and human-reviewed knowledge-base updates.

## Current MVP approach

```text
Markdown documents -> document processor -> selected context -> prompt template -> LLM output
```

The MVP demonstrates RAG thinking without using embeddings, vector databases, or semantic retrieval.

## Future RAG architecture

```text
Markdown documents
-> cleaning
-> chunking
-> embeddings
-> vector database
-> semantic retrieval
-> context ranking
-> prompt assembly
-> LLM generation
-> source-aware output
-> human review
-> knowledge-base refresh
```

## Development phases

### Phase 1: Advanced markdown retrieval

Objective: Improve relevance without adding a vector database.

Features:

- heading-based section extraction
- keyword matching
- topic-based document selection
- source labels
- context size control
- retrieval logs

Future files:

```text
src/section_extractor.py
src/context_selector.py
outputs/retrieval_logs/
```

### Phase 2: Embeddings and vector search

Objective: Add semantic search so the system can retrieve relevant knowledge-base chunks even when the user wording differs from the document wording.

Features:

- split markdown files into chunks
- generate embeddings
- store embeddings in a vector database
- retrieve top relevant chunks
- add retrieved chunks to prompt templates

Future files:

```text
src/chunker.py
src/embedding_service.py
src/vector_store.py
src/retriever.py
```

Possible dependencies:

```text
chromadb
faiss-cpu
sentence-transformers
```

### Phase 3: Full RAG pipeline

Objective: Build a complete retrieval-augmented generation workflow with traceability.

Components:

1. Document ingestion
2. Document cleaning
3. Chunking
4. Embedding generation
5. Vector database storage
6. Query embedding
7. Semantic retrieval
8. Chunk ranking
9. Prompt construction
10. LLM generation
11. Source-aware output
12. Human review
13. Feedback loop
14. Knowledge-base refresh

Future file:

```text
src/rag_pipeline.py
```

### Phase 4: Dynamic and regularly updated data

Objective: Make the knowledge base updateable while preserving human control.

Workflow:

```text
New source collected
-> saved as markdown draft
-> reviewed by human
-> approved for knowledge base
-> embedded or indexed
-> available for retrieval
```

Possible sources:

- official energy reports
- policy documents
- market updates
- competitor positioning
- client feedback
- project case studies
- content performance data

### Phase 5: Consulting-grade RAG system

Objective: Create a client-ready AI consulting and integration system.

Features:

- Streamlit interface
- reviewer approval workflow
- content calendar
- analytics tracking
- retrieval-quality evaluation
- client-ready demo

## Future RAG functional requirements

| ID | Requirement |
|---|---|
| FR-RAG-001 | The system shall split markdown documents into retrievable chunks. |
| FR-RAG-002 | The system shall generate embeddings for each approved knowledge-base chunk. |
| FR-RAG-003 | The system shall store embeddings in a local or hosted vector database. |
| FR-RAG-004 | The system shall convert user content requests into retrieval queries. |
| FR-RAG-005 | The system shall retrieve the most relevant chunks for each request. |
| FR-RAG-006 | The system shall assemble prompts using retrieved chunks, company context, and task templates. |
| FR-RAG-007 | The system shall generate outputs with source-aware notes. |
| FR-RAG-008 | The system shall log retrieved chunks for transparency and evaluation. |
| FR-RAG-009 | The system shall support periodic updates of the knowledge base. |
| FR-RAG-010 | The system shall require human approval before new sources are added to the trusted knowledge base. |

## Future RAG acceptance criteria

### FR-RAG-001 Acceptance Criteria

- Markdown files are split into chunks of defined size.
- Each chunk keeps metadata, including source file, heading, and source type.
- Empty or duplicate chunks are ignored.

### FR-RAG-002 Acceptance Criteria

- Each chunk receives an embedding.
- Embeddings are generated through a selected embedding model.
- Embedding errors are handled gracefully.

### FR-RAG-003 Acceptance Criteria

- Embeddings are stored in a vector database.
- The database can be rebuilt from markdown files.
- The system can query the database successfully.

### FR-RAG-005 Acceptance Criteria

- A user query returns the top relevant chunks.
- Retrieved chunks include source metadata.
- The system logs retrieval results.

### FR-RAG-007 Acceptance Criteria

- Generated content is based on retrieved context.
- The system avoids unsupported claims.
- Source-aware notes are included for human review.

## Scope decision

Full RAG, embeddings, and vector databases are excluded from the MVP because they are optional extras beyond the required scope. They are documented here as a future development path for a more advanced AI consulting and integration version of the system.

## Consulting interpretation

From an AI consulting and integration perspective, the MVP validates the business workflow first: two knowledge bases, markdown processing, LLM API integration, prompt templates, content generation, uniqueness evaluation, and Kanban/specs discipline.

The RAG implementation is then positioned as the next integration layer. Instead of adding unnecessary complexity at MVP stage, the system is designed so that embeddings, vector search, retrieval logs, and source-aware generation can be added later without redesigning the full architecture.

This demonstrates technical discipline and consulting maturity: validate the business process first, then scale the intelligence layer.
