# 009 - Post-Refactor RAG Architecture Diagram

## Purpose

This diagram document shows the project architecture after the Stage 9 refactor checkpoint.

It explains how the school course catalog data moves from source files into ChromaDB, how student queries are searched, how RAG context is filtered, and how synthetic query testing validates the final behavior.

The diagrams are intentionally simple and portfolio-friendly.

---

## Diagram 1 - Complete Project Flow

```mermaid
flowchart TD
    A["Synthetic School Course Catalog Data"] --> B["Source Data Quality Review"]

    A1["XLSX Source File<br/>Primary structured data"] --> A
    A2["PDF Source File<br/>Secondary document-style data"] --> A

    B --> C{"Data suitable for ingestion?"}

    C -->|"Yes"| D["XLSX Ingestion<br/>xlsx_loader.py"]
    C -->|"Yes"| E["PDF Ingestion<br/>pdf_loader.py"]
    C -->|"Needs review"| F["Review or improve source data"]

    D --> G["Course Records JSON<br/>course_catalog_records.json"]
    E --> H["PDF Text JSON<br/>course_catalog_pdf_text.json"]

    G --> I["Text Preparation and Chunking<br/>text_preparation.py"]
    I --> J["Course Chunks JSON<br/>course_catalog_chunks.json"]

    J --> K["ChromaDB Collection Setup<br/>vector_store.py"]
    K --> L["Local ChromaDB Runtime<br/>chroma_db/ ignored by Git"]
    L --> M["course_catalog Collection<br/>HNSW + Cosine Similarity"]

    M --> N["Similarity Search<br/>similarity_search.py"]
    N --> O["Ranked Course Matches<br/>metadata + distance + score"]

    O --> P["RAG Context Filtering<br/>rag_context.py"]
    P --> Q["Answer Generation<br/>rag_answer_builder.py"]
    Q --> R["RAG Orchestration<br/>rag_response.py"]

    R --> S["Terminal Recommendation Output"]
    R --> T["RAG Response Report<br/>rag_response_results.json"]

    U["Synthetic Query Testing<br/>synthetic_query_testing.py"] --> N
    U --> P
    U --> Q
    U --> V["Synthetic Query Test Report<br/>synthetic_query_test_results.json"]
```

---

## Diagram 2 - RAG Runtime Workflow

```mermaid
flowchart LR
    A["Student Natural-Language Query"] --> B["similarity_search.py"]

    B --> C["Query Embedding"]
    C --> D["ChromaDB course_catalog Collection<br/>HNSW + Cosine Similarity"]

    D --> E["Ranked Course Matches"]
    E --> F["rag_context.py<br/>Format, filter, and rerank context"]

    F --> G["Selected RAG Context"]
    G --> H["rag_answer_builder.py<br/>Build template-based answer"]

    H --> I["rag_response.py<br/>Orchestrate workflow"]
    I --> J["Readable Course Recommendation"]
    I --> K["JSON Report<br/>rag_response_results.json"]
```

---

## Diagram 3 - Refactored Module Responsibilities

```mermaid
flowchart TD
    A["Student Query"] --> B["similarity_search.py"]

    B --> B1["Connect to ChromaDB"]
    B --> B2["Run vector similarity search"]
    B --> B3["Return ranked matches"]

    B3 --> C["rag_context.py"]

    C --> C1["Format retrieved matches"]
    C --> C2["Extract useful course fields"]
    C --> C3["Remove broad query terms"]
    C --> C4["Detect direct intent signals"]
    C --> C5["Filter weak broad-word matches"]
    C --> C6["Rerank selected context"]

    C6 --> D["rag_answer_builder.py"]

    D --> D1["Build single-course answer"]
    D --> D2["Build multi-course answer"]

    D1 --> E["rag_response.py"]
    D2 --> E

    E --> E1["Parse CLI arguments"]
    E --> E2["Call search, context, and answer modules"]
    E --> E3["Save RAG report"]
    E --> E4["Print terminal output"]

    F["synthetic_query_testing.py"] --> B
    F --> C
    F --> D
    F --> F1["Check expected used course IDs"]
    F --> F2["Check expected excluded course IDs"]
    F --> F3["Save test report"]
```

---

## Diagram 4 - Synthetic Query Validation Workflow

```mermaid
flowchart TD
    A["Synthetic Student Query Test Cases"] --> B["synthetic_query_testing.py"]

    B --> C["Run similarity search"]
    C --> D["Collect raw retrieved course matches"]

    D --> E["Format and filter RAG context"]
    E --> F["Build simple answer"]

    F --> G["Compare used course IDs<br/>against expected course IDs"]
    F --> H["Compare excluded course IDs<br/>against expected exclusions"]

    G --> I{"Did expected courses appear?"}
    H --> J{"Were unwanted courses excluded?"}

    I -->|"Yes"| K["Pass check"]
    I -->|"No"| L["Fail check"]

    J -->|"Yes"| K
    J -->|"No"| L

    K --> M["Synthetic Query Test Report<br/>synthetic_query_test_results.json"]
    L --> M

    M --> N{"All tests passed?"}
    N -->|"Yes"| O["Refactor behavior preserved"]
    N -->|"No"| P["Review retrieval, filtering, or expectations"]
```

---

## Key Design Notes

The project uses the XLSX source file as the primary structured course catalog.

The PDF source file is included to demonstrate document-style ingestion and to show how PDF extraction can differ from structured spreadsheet ingestion.

The ChromaDB collection is named:

```text
course_catalog
```

The collection uses:

- persistent local ChromaDB storage
- HNSW vector search
- cosine similarity
- metadata attached to each course chunk

The RAG response layer is template-based.

No external LLM is used in this stage.

This keeps the project:

- simple
- inspectable
- explainable
- suitable for a portfolio demo

---

## Important Filtering Example

The query:

```text
I like biology and environmental science.
```

should use:

- `SCI-101 - Biology 101`
- `SCI-205 - Environmental Science`

It should exclude:

- `CS-101 - Computer Science Basics`

This matters because `Computer Science Basics` can appear as a weak raw retrieval match due to the broad word:

```text
science
```

The refactored `rag_context.py` module keeps the final response focused while still preserving raw and excluded context in the JSON report.

---

## Generated Reports

The project generates these inspectable reports:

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

---

## Data Quality Note

Data quality is fundamental for school RAG systems.

The quality of retrieval and recommendation output depends on:

- accurate course titles
- clear descriptions
- useful keywords
- correct grade levels
- meaningful recommended student profiles
- consistent metadata

The current project uses clean synthetic data.

In a real school system, course data would need regular review before being used with students, staff, or families.

---

## Stage Outcome

The Stage 9 post-refactor architecture separates:

- source data review
- ingestion
- chunk preparation
- vector storage
- similarity search
- RAG context filtering
- answer generation
- response orchestration
- synthetic query validation

This completes the architecture diagram needed before Stage 10 portfolio documentation polish.