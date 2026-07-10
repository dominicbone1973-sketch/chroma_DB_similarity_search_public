# ChromaDB Similarity Search - School Course Catalog RAG Demo

## Project Overview

This project demonstrates a basic/intermediate RAG and similarity search workflow using a synthetic school course catalog.

The project shows how structured school course data can be reviewed, ingested, prepared as searchable chunks, stored in ChromaDB, queried with semantic similarity search, and used to generate a simple RAG-style course recommendation response.

The goal is not to build a production system.

The goal is to create a clear, working AI portfolio project that demonstrates the core workflow behind a small retrieval-based course recommendation assistant.

## Portfolio Workflow Diagram

![School Course Catalog RAG Workflow](docs/diagrams/portfolio_rag_workflow_clean_v2.png)

## What This Project Demonstrates

This project demonstrates:

- source data quality review
- XLSX ingestion
- PDF ingestion
- text preparation and chunking
- metadata tagging
- ChromaDB collection setup
- embeddings
- HNSW similarity search
- cosine similarity
- RAG context filtering
- template-based RAG response generation
- synthetic query testing
- post-refactor validation

## Technology Stack

The project uses:

- Python
- ChromaDB
- Pandas
- PyPDF
- OpenPyXL
- JSON processed outputs
- Mermaid documentation diagrams
- Git and GitHub

## Project Scope

This is a local portfolio project.

The current version uses:

- synthetic school course catalog data
- a local ChromaDB persistent collection
- ChromaDB default embeddings
- cosine similarity
- HNSW vector search
- a template-based response layer
- synthetic query validation

The current version does not use an external LLM.

This keeps the project simple, inspectable, and easy to explain.

## Source Data

The project uses two synthetic source files:

```text
data/source/school_course_catalog_synthetic.xlsx
data/source/school_course_catalog_synthetic.pdf
```

The XLSX file is the primary structured source.

The PDF file is the secondary document-style source.

The XLSX source is used for the main searchable course records, embeddings, similarity search, and RAG response pipeline.

The PDF source demonstrates document-style ingestion and highlights how PDF extraction can differ from structured spreadsheet processing.

## Data Quality Principle

Data quality is fundamental for school RAG systems.

The quality of search and recommendation output depends on the quality of the course catalog records.

Before building embeddings or ChromaDB collections, the source data is reviewed for:

- file availability
- expected fields
- course record count
- text readability
- ingestion readiness

In a real school environment, course titles, descriptions, keywords, grade levels, and recommended student profiles would need regular review before being used with students, staff, or families.

## End-to-End Pipeline

The project pipeline is:

```text
Source data
→ source data quality review
→ XLSX and PDF ingestion
→ processed JSON files
→ text preparation and chunking
→ ChromaDB collection setup
→ embeddings and HNSW similarity search
→ RAG context filtering
→ template-based recommendation response
→ synthetic query testing
```

## ChromaDB Collection

The local ChromaDB collection is named:

```text
course_catalog
```

The collection stores embedded course chunks with metadata.

The collection uses:

- local persistent ChromaDB storage
- HNSW vector search
- cosine similarity
- metadata attached to each course document

The local ChromaDB runtime folder is:

```text
chroma_db/
```

This folder is generated locally and ignored by Git.

## RAG Response Design

The project includes a simple RAG-style response layer.

The response layer:

- retrieves relevant course matches
- filters weak broad-word matches
- supports single-course recommendations
- supports multi-course recommendations
- generates a readable template-based response
- saves an inspectable JSON report

No external LLM is used in the current version.

This makes the response behavior easy to inspect and explain.

## Important Filtering Example

A key test query is:

```text
I like biology and environmental science.
```

The expected used courses are:

```text
SCI-101 - Biology 101
SCI-205 - Environmental Science
```

The expected excluded course is:

```text
CS-101 - Computer Science Basics
```

This matters because `Computer Science Basics` may appear as a weak raw retrieval match due to the broad word `science`.

The refactored RAG context filter keeps the final answer focused while preserving raw and excluded context in the JSON report.

## Synthetic Query Testing

The project includes a synthetic query test runner:

```text
src/chroma_similarity_search/synthetic_query_testing.py
```

The test runner checks realistic student-style queries against the retrieval and RAG response pipeline.

It validates:

- focused subject queries
- mixed-interest queries
- broad-word false positives
- expected used course IDs
- expected excluded course IDs
- saved answer previews

After the Stage 9 refactor, all 10 synthetic query tests passed.

The generated test report is saved to:

```text
data/processed/synthetic_query_test_results.json
```

## Refactored RAG Modules

The Stage 9 refactor split the RAG response pipeline into clearer modules.

```text
similarity_search.py
```

Runs ChromaDB similarity search.

```text
rag_context.py
```

Formats, filters, and reranks retrieved context.

```text
rag_answer_builder.py
```

Builds single-course and multi-course template-based answers.

```text
rag_response.py
```

Orchestrates the RAG workflow and saves the response report.

```text
synthetic_query_testing.py
```

Runs synthetic validation tests.

## Repository Structure

```text
chroma_DB_similarity_search/
├── data/
│   ├── processed/
│   │   ├── source_data_quality_review.json
│   │   ├── course_catalog_records.json
│   │   ├── course_catalog_pdf_text.json
│   │   ├── course_catalog_chunks.json
│   │   ├── chroma_collection_report.json
│   │   ├── similarity_search_results.json
│   │   ├── rag_response_results.json
│   │   └── synthetic_query_test_results.json
│   ├── sample_documents/
│   └── source/
│       ├── school_course_catalog_synthetic.xlsx
│       └── school_course_catalog_synthetic.pdf
├── docs/
│   ├── diagrams/
│   │   ├── 009_post_refactor_rag_architecture.md
│   │   ├── portfolio_rag_workflow_clean_v2.mmd
│   │   └── portfolio_rag_workflow_clean_v2.png
│   ├── development_log/
│   ├── stage_architecture_notes/
│   └── architecture.md
├── src/
│   └── chroma_similarity_search/
│       ├── config.py
│       ├── source_data_review.py
│       ├── xlsx_loader.py
│       ├── pdf_loader.py
│       ├── text_preparation.py
│       ├── vector_store.py
│       ├── similarity_search.py
│       ├── rag_context.py
│       ├── rag_answer_builder.py
│       ├── rag_response.py
│       └── synthetic_query_testing.py
├── tests/
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## How to Run the Pipeline

Run the files from the project root.

### 1. Review source data

```powershell
python src/chroma_similarity_search/source_data_review.py
```

### 2. Load XLSX course records

```powershell
python src/chroma_similarity_search/xlsx_loader.py
```

### 3. Extract PDF text

```powershell
python src/chroma_similarity_search/pdf_loader.py
```

### 4. Prepare searchable course chunks

```powershell
python src/chroma_similarity_search/text_preparation.py
```

### 5. Create the ChromaDB collection

```powershell
python src/chroma_similarity_search/vector_store.py
```

### 6. Run similarity search

```powershell
python src/chroma_similarity_search/similarity_search.py "I like biology and environmental science" --top-k 5
```

### 7. Generate a simple RAG response

```powershell
python src/chroma_similarity_search/rag_response.py "I like biology and environmental science" --top-k 5
```

### 8. Run synthetic query testing

```powershell
python src/chroma_similarity_search/synthetic_query_testing.py
```

## Example Queries

Try:

```powershell
python src/chroma_similarity_search/rag_response.py "I need help with essays, grammar, and citations."
```

```powershell
python src/chroma_similarity_search/rag_response.py "I like English and Biology" --top-k 5
```

```powershell
python src/chroma_similarity_search/rag_response.py "I want to learn coding, debugging, algorithms, and apps."
```

```powershell
python src/chroma_similarity_search/rag_response.py "I like biology and environmental science" --top-k 5
```

## Generated Outputs

The project generates inspectable JSON reports in:

```text
data/processed/
```

Important outputs include:

- `source_data_quality_review.json`
- `course_catalog_records.json`
- `course_catalog_pdf_text.json`
- `course_catalog_chunks.json`
- `chroma_collection_report.json`
- `similarity_search_results.json`
- `rag_response_results.json`
- `synthetic_query_test_results.json`

## Current Limitations

The current project is intentionally limited.

Limitations include:

- synthetic data only
- small course catalog
- local ChromaDB storage only
- no external LLM
- no web app interface
- template-based responses
- simple filtering logic
- no production authentication or permissions
- no real student data

## Future Improvements

Possible future improvements include:

- add an external LLM response layer
- add metadata filters by department or grade level
- add a Streamlit or FastAPI interface
- add unit tests
- add evaluation metrics
- expand the synthetic course catalog
- improve PDF chunking
- support larger document collections
- add data governance documentation for school use

## Portfolio Summary

This project demonstrates a complete local RAG-style workflow:

```text
clean data
→ structured ingestion
→ searchable chunks
→ ChromaDB vector search
→ filtered RAG context
→ explainable course recommendation
→ synthetic validation
```

It is designed to be simple enough to understand, but complete enough to show practical AI engineering skills.