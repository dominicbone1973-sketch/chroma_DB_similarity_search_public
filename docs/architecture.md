# Project Architecture

## Project Overview

This project demonstrates a basic/intermediate RAG and similarity search system using a synthetic school course catalog.

The system uses:

- source course catalog data
- source data quality review
- ingestion pipelines
- text preparation and chunking
- embeddings
- ChromaDB collections
- HNSW similarity search
- cosine similarity
- metadata-based explainability
- RAG context filtering
- a simple template-based RAG-style response
- synthetic query testing
- a post-refactor validation workflow

The goal is not to build a production system.

The goal is to show a clear, working AI portfolio project that demonstrates the core workflow of a small RAG-style course recommendation system.

The project is intentionally lightweight, inspectable, and portfolio-ready.

## Core Design Principle

The quality of a RAG system depends on the quality of the data it retrieves.

Before building embeddings or ChromaDB collections, the source data must be reviewed for clarity, structure, and usefulness.

For this project, the data quality review happens before ingestion.

Data quality remains a fundamental principle for school RAG systems.

In a real school setting, course recommendation quality would depend on:

- accurate course titles
- clear descriptions
- useful keywords
- correct grade levels
- meaningful recommended student profiles
- consistent metadata
- regular review by school staff

## Source Data

The project uses two synthetic course catalog files:

- `data/source/school_course_catalog_synthetic.xlsx`
- `data/source/school_course_catalog_synthetic.pdf`

The XLSX file is the primary structured source.

The PDF file is the secondary document-style source.

The XLSX file is used as the main source for structured course records, chunks, embeddings, similarity search, and RAG responses.

The PDF file is used to demonstrate document-style ingestion and to show how PDF extraction can differ from structured spreadsheet ingestion.

## Target ChromaDB Collection

The ChromaDB collection is:

```text
course_catalog
```

This collection stores embedded course records and supports semantic similarity search.

The collection uses:

- ChromaDB persistent local storage
- HNSW vector search
- cosine similarity
- metadata attached to each course document

The local ChromaDB runtime folder is:

```text
chroma_db/
```

This folder is ignored by Git because it is generated locally.

## Current Stage

The project has completed:

`Stage 1 - Folder Creation and Raw Data Ingestion`

`Stage 2 - Source Data Quality Review`

`Stage 3 - XLSX Ingestion Pipeline`

`Stage 4 - PDF Ingestion Pipeline`

`Stage 5 - Text Preparation and Chunking`

`Stage 6 - ChromaDB Collection Setup`

`Stage 7 - Embeddings and HNSW Similarity Search`

`Stage 8 - Simple RAG Response`

`Stage 9A - Baseline Synthetic Query Testing`

`Stage 9B - Refactor Checkpoint and Post-Refactor Validation`

The project is now moving into:

`Stage 10 - Portfolio Documentation Polish`

## Completed Stage Summary

### Stage 1 - Folder Creation and Raw Data Ingestion

The project folder structure was created with clear locations for source data, processed data, documentation, diagrams, source code, and tests.

The raw synthetic course catalog files were added to:

```text
data/source/
```

Source files added:

- `school_course_catalog_synthetic.xlsx`
- `school_course_catalog_synthetic.pdf`

### Stage 2 - Source Data Quality Review

The raw source files were reviewed before ingestion.

The review confirmed:

- the XLSX source file exists
- the PDF source file exists
- the XLSX file contains 12 course records
- the expected course catalog fields are present
- the PDF contains readable extracted text
- the target ChromaDB collection will be named `course_catalog`

The generated review report was saved to:

```text
data/processed/source_data_quality_review.json
```

### Stage 3 - XLSX Ingestion Pipeline

The structured XLSX course catalog was loaded successfully.

The ingestion pipeline confirmed:

- 12 course records were loaded
- spreadsheet headers were normalized
- each course row was converted into a Python dictionary
- expected course catalog fields were present
- processed records were saved as JSON

The processed course records were saved to:

```text
data/processed/course_catalog_records.json
```

### Stage 4 - PDF Ingestion Pipeline

The PDF course catalog was loaded successfully as a secondary document-style source.

The ingestion pipeline confirmed:

- the PDF source file exists
- 4 PDF pages were extracted
- 9,590 text characters were extracted
- page-level text was preserved
- combined document text was created
- processed PDF text was saved as JSON

The processed PDF output was saved to:

```text
data/processed/course_catalog_pdf_text.json
```

### Stage 5 - Text Preparation and Chunking

The structured course catalog records were prepared for later embedding and ChromaDB storage.

The text preparation pipeline confirmed:

- 12 course chunks were created
- one course record became one searchable chunk
- each chunk includes a stable ID
- each chunk includes searchable document text
- each chunk includes metadata tags
- cosine similarity is the planned similarity space

The processed chunk output was saved to:

```text
data/processed/course_catalog_chunks.json
```

### Stage 6 - ChromaDB Collection Setup

The prepared course chunks were stored in a local ChromaDB collection.

The ChromaDB setup confirmed:

- the collection name is `course_catalog`
- 12 course documents were stored
- cosine similarity was configured
- HNSW indexing was used through ChromaDB
- metadata tags were stored with each document
- a collection setup report was created

The collection report was saved to:

```text
data/processed/chroma_collection_report.json
```

The local ChromaDB runtime folder was created at:

```text
chroma_db/
```

The `chroma_db/` folder is ignored by Git because it is generated locally.

### Stage 7 - Embeddings and HNSW Similarity Search

The ChromaDB collection was queried using natural-language student questions.

The similarity search pipeline confirmed:

- the `course_catalog` collection can be searched
- embedded student queries return relevant course matches
- cosine similarity is used
- HNSW vector search is used through ChromaDB
- metadata is returned with each result
- weak matches can be filtered with a minimum similarity threshold
- mixed-interest queries can return multiple relevant courses

The latest similarity search output was saved to:

```text
data/processed/similarity_search_results.json
```

### Stage 8 - Simple RAG Response

A simple RAG-style response layer was added.

The RAG response pipeline confirmed:

- retrieved course matches can be used as grounding context
- single-interest queries can produce one main recommendation
- mixed-interest queries can produce multiple main recommendations
- weak broad-word matches can be excluded from the final answer
- raw retrieval results remain available for inspection
- the response is generated without an external LLM
- the response does not invent courses outside the retrieved context

The latest RAG response output was saved to:

```text
data/processed/rag_response_results.json
```

### Stage 9A - Baseline Synthetic Query Testing

A baseline synthetic query test runner was added before the planned refactor.

The test runner checked realistic student-style queries against the similarity search and simple RAG response pipeline.

The baseline test runner confirmed that the project can test:

- focused subject queries
- mixed-interest queries
- weak broad-word false positives
- expected used course IDs
- expected excluded course IDs
- saved answer previews

The baseline test report was saved to:

```text
data/processed/synthetic_query_test_results.json
```

This baseline was used to compare behavior after the Stage 9 refactor.

### Stage 9B - Refactor Checkpoint and Post-Refactor Validation

A small Codex-assisted refactor checkpoint was completed after baseline synthetic query testing.

The purpose was to improve code organization before final portfolio documentation.

The RAG response logic was split into clearer files:

- `rag_context.py`
- `rag_answer_builder.py`
- `rag_response.py`

The synthetic query test runner was also updated to use the refactored helper files.

The refactor preserved the expected retrieval and response behavior.

After the refactor, the synthetic query tests were rerun.

All 10 synthetic query tests passed after the refactor.

The post-refactor validation confirmed that the system still handled:

- focused subject queries
- mixed-interest queries
- broad-word false positives
- expected used course IDs
- expected excluded course IDs

The post-refactor test report was saved to:

```text
data/processed/synthetic_query_test_results.json
```

## End-to-End Architecture Flow

```mermaid
flowchart TD
    A[Raw Source Data] --> B[Source Data Quality Review]

    A1[XLSX Course Catalog] --> A
    A2[PDF Course Catalog] --> A

    B --> C{Is the data suitable for ingestion?}

    C -->|Yes| D[XLSX Ingestion]
    C -->|Yes| E[PDF Ingestion]
    C -->|Needs review| F[Improve or clean source data]

    D --> G[Course Records JSON]
    E --> H[PDF Text JSON]

    G --> I[Text Preparation and Chunking]
    I --> J[Course Catalog Chunks JSON]

    J --> K[ChromaDB Collection Setup]
    K --> L[course_catalog Collection]

    L --> M[Similarity Search]
    M --> N[RAG Context Filtering]
    N --> O[Template-Based RAG Response]
    O --> P[Synthetic Query Testing]
    P --> Q[Portfolio Documentation]
```

## RAG Workflow

```mermaid
flowchart LR
    A[Student Query] --> B[Query Embedding]
    B --> C[ChromaDB HNSW Similarity Search]
    C --> D[Ranked Course Matches]
    D --> E[RAG Context Filtering]
    E --> F[Template-Based RAG Response]
    F --> G[Course Recommendation Output]
```

## Post-Refactor RAG Module Flow

```mermaid
flowchart TD
    A[Student natural-language query] --> B[similarity_search.py]

    B --> C[ChromaDB Persistent Collection]
    C --> D[course_catalog collection]

    D --> E[Ranked similarity search results]
    E --> F[rag_context.py]

    F --> F1[Format retrieved course matches]
    F --> F2[Extract query intent signals]
    F --> F3[Filter weak broad-word matches]
    F --> F4[Rerank selected RAG context]

    F4 --> G[rag_answer_builder.py]

    G --> G1[Single-course answer]
    G --> G2[Multi-course answer]

    G1 --> H[rag_response.py]
    G2 --> H[rag_response.py]

    H --> I[Terminal response]
    H --> J[data/processed/rag_response_results.json]

    K[synthetic_query_testing.py] --> B
    K --> F
    K --> G
    K --> L[data/processed/synthetic_query_test_results.json]
```

## Source and Processing Flow

```mermaid
flowchart TD
    A[data/source/school_course_catalog_synthetic.xlsx] --> B[xlsx_loader.py]
    C[data/source/school_course_catalog_synthetic.pdf] --> D[pdf_loader.py]

    B --> E[data/processed/course_catalog_records.json]
    D --> F[data/processed/course_catalog_pdf_text.json]

    E --> G[text_preparation.py]
    G --> H[data/processed/course_catalog_chunks.json]

    H --> I[vector_store.py]
    I --> J[ChromaDB course_catalog collection]

    J --> K[similarity_search.py]
    K --> L[rag_context.py]
    L --> M[rag_answer_builder.py]
    M --> N[rag_response.py]
```

## Synthetic Query Validation Flow

```mermaid
flowchart TD
    A[Synthetic test cases] --> B[synthetic_query_testing.py]
    B --> C[Run similarity search]
    C --> D[Format and filter RAG context]
    D --> E[Build simple answer]
    E --> F[Compare used course IDs with expected course IDs]
    F --> G[Compare excluded course IDs with expected exclusions]
    G --> H[data/processed/synthetic_query_test_results.json]

    H --> I{Tests pass?}
    I -->|Yes| J[Refactor behavior preserved]
    I -->|No| K[Review retrieval, filtering, or expectations]
```

## XLSX vs PDF Processing Note

The project uses both XLSX and PDF source files to demonstrate two common school data formats.

The XLSX source provides structured records with consistent fields.

Each course is loaded from a spreadsheet row and converted into a clean JSON dictionary.

The PDF source provides document-style text extracted from pages.

Because PDF extraction depends on document layout, the processed PDF output may contain minor formatting differences when compared with the XLSX records.

These differences may include:

- line breaks in different places
- repeated page headings
- spacing changes between words
- slight word-joining artifacts from PDF extraction
- page-level document structure instead of row-level records

This is expected behavior for simple PDF ingestion.

It is useful to document because real-world RAG systems often need to handle imperfect document extraction.

For this project, the XLSX file remains the primary structured source for course records.

The PDF file remains the secondary document-style source for comparison and future RAG context testing.

## Metadata and Similarity Design

The prepared course chunks include metadata tags that support ChromaDB storage and search result explanation.

Important metadata fields include:

- `course_id`
- `course_title`
- `department`
- `grade_level`
- `source_type`
- `record_type`
- `similarity_space`

The project uses cosine similarity for the course catalog collection.

Cosine similarity is a good fit for this demo because the system is comparing text meaning through embeddings.

## ChromaDB Collection Design

The local ChromaDB collection is named:

```text
course_catalog
```

The collection stores the prepared course chunks from:

```text
data/processed/course_catalog_chunks.json
```

Each document is stored with:

- a stable ID
- searchable course text
- metadata tags
- an embedding generated by ChromaDB

The collection uses ChromaDB HNSW indexing with cosine similarity.

## Similarity Search Design

The similarity search pipeline connects to the existing ChromaDB collection and queries it with natural-language student questions.

The search returns ranked course matches with:

- course title
- course ID
- department
- grade level
- distance
- similarity score
- match quality
- document preview

The search pipeline includes a minimum similarity threshold to reduce weak matches.

The default threshold is:

```text
0.30
```

This allows both focused and mixed-interest student questions to return useful results.

## Simple RAG Response Design

The simple RAG response pipeline uses similarity search results as retrieved context.

The response is generated using a Python template rather than an external LLM.

This keeps the current system:

- simple
- inspectable
- explainable
- suitable for a portfolio demo

The RAG response can produce either:

- a single-course recommendation
- a multi-course recommendation

The response layer also applies an additional context filter.

This helps prevent weak broad-word matches from appearing in the final answer.

For example, the query:

```text
I like biology and environmental science
```

should use:

- `Biology 101`
- `Environmental Science`

It should not include:

- `Computer Science Basics`

only because the word `science` appears.

The RAG response report preserves both used and excluded context so the decision remains inspectable.

## Post-Refactor RAG Module Design

After Stage 9B, the RAG response pipeline was split into clearer modules.

### `similarity_search.py`

Runs ChromaDB similarity search against the local `course_catalog` collection.

It returns ranked course matches with metadata, distance, similarity score, and match quality.

### `rag_context.py`

Prepares retrieved matches for response generation.

It formats matches, extracts course fields, checks query intent terms, filters weak broad-word matches, and reranks selected context.

This module contains the key filtering logic that prevents broad words such as `science` from creating weak false-positive answers.

### `rag_answer_builder.py`

Builds simple template-based responses from selected RAG context.

It supports both single-course and multi-course recommendation answers.

It does not retrieve data, filter context, or save reports.

### `rag_response.py`

Orchestrates the RAG workflow.

It accepts a student query, runs similarity search, filters context, builds an answer, saves a JSON report, and prints terminal output.

### `synthetic_query_testing.py`

Runs a set of realistic student-style queries to validate the retrieval and response behavior.

It checks expected used courses and expected excluded courses.

This module confirms that refactoring did not break expected behavior.

## Synthetic Query Testing Design

The synthetic query test runner validates expected behavior using realistic student-style queries.

It checks:

- focused subject queries
- mixed-interest queries
- weak broad-word false positives
- expected used course IDs
- expected excluded course IDs
- saved answer previews

The most important regression test is:

```text
I like biology and environmental science.
```

Expected used courses:

- `SCI-101 - Biology 101`
- `SCI-205 - Environmental Science`

Expected excluded course:

- `CS-101 - Computer Science Basics`

This confirms that the RAG context filter can distinguish environmental science intent from a weak computer science match caused by the broad word `science`.

## Generated Outputs

The project creates the following tracked processed outputs:

- `data/processed/source_data_quality_review.json`
- `data/processed/course_catalog_records.json`
- `data/processed/course_catalog_pdf_text.json`
- `data/processed/course_catalog_chunks.json`
- `data/processed/chroma_collection_report.json`
- `data/processed/similarity_search_results.json`
- `data/processed/rag_response_results.json`
- `data/processed/synthetic_query_test_results.json`

The local generated ChromaDB runtime folder is:

```text
chroma_db/
```

This folder is ignored by Git.

## Main Python Modules

The main source files are:

- `config.py`
- `source_data_review.py`
- `xlsx_loader.py`
- `pdf_loader.py`
- `text_preparation.py`
- `vector_store.py`
- `similarity_search.py`
- `rag_context.py`
- `rag_answer_builder.py`
- `rag_response.py`
- `synthetic_query_testing.py`

## Architecture Diagram File

A separate Stage 9 architecture diagram is planned at:

```text
docs/diagrams/009_post_refactor_rag_architecture.md
```

This file should show:

- source data processing
- ChromaDB collection setup
- similarity search
- RAG context filtering
- answer generation
- synthetic query validation

## Data Quality Principle

Data quality is fundamental for school RAG systems.

This project currently relies on clean synthetic XLSX records for the primary searchable course catalog.

The quality of search and response output depends on:

- accurate course titles
- clear descriptions
- useful keywords
- correct grade levels
- meaningful recommended student profiles
- consistent metadata

In a real school system, this data would need regular review before being used by students, staff, or families.

## Next Stage

The project is now moving into:

`Stage 10 - Portfolio Documentation Polish`

Stage 10 will focus on making the project easier to understand as a portfolio piece.

The final documentation should explain:

- what the project does
- why ChromaDB was used
- how source data becomes searchable chunks
- how embeddings and cosine similarity support search
- how RAG context filtering improves answer quality
- how synthetic query testing validates behavior
- why data quality matters in school RAG systems