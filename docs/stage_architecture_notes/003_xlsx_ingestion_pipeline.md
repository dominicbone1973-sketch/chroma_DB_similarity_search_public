# 003 - XLSX Ingestion Pipeline

## Stage Purpose

This stage begins the structured ingestion pipeline for the school course catalog RAG demo.

The goal is to load course records from the XLSX source file and convert each spreadsheet row into a clean Python record that can be used in later stages.

This stage focuses only on reading structured data.

It does not create embeddings, ChromaDB collections, similarity search, or RAG responses yet.

## What Will Be Added

This stage will add Python code to load course records from:

`data/source/school_course_catalog_synthetic.xlsx`

The ingestion code will:

- open the XLSX file
- read the active worksheet
- normalize column names
- load each course row
- preserve useful course metadata
- convert course records into dictionaries
- save the processed records to a JSON file

The expected processed output will be:

`data/processed/course_catalog_records.json`

The course records should include fields such as:

- `course_id`
- `course_title`
- `department`
- `grade_level`
- `description`
- `learning_outcomes`
- `keywords`
- `recommended_for`
- `data_quality_note`
- `last_reviewed`

## Why This Matters

The XLSX file is the primary structured source for this project.

Structured ingestion matters because each course needs to become a consistent record before it can be embedded and stored in ChromaDB.

If the ingestion step is weak, later stages will also be weak.

Clean ingestion supports:

- reliable metadata
- better course text preparation
- easier debugging
- repeatable processing
- better semantic retrieval later

For a school RAG system, this step helps ensure that student questions are matched against clear and complete course records.

## Stage Outcome

Stage 3 was completed successfully.

The XLSX ingestion pipeline loaded the structured course catalog from:

`data/source/school_course_catalog_synthetic.xlsx`

The loader created the processed output file:

`data/processed/course_catalog_records.json`

The ingestion confirmed:

- 12 course records were loaded
- column names were normalized
- each spreadsheet row was converted into a Python dictionary
- expected course catalog fields were present
- processed records were saved as JSON

The processed records are now ready for later text preparation, embedding, and ChromaDB collection storage.

## Stage Outcome

Stage 3 was completed successfully.

The XLSX ingestion pipeline loaded structured course catalog data from:

`data/source/school_course_catalog_synthetic.xlsx`

The pipeline created the processed output file:

`data/processed/course_catalog_records.json`

The ingestion confirmed:

- 12 course records were loaded
- spreadsheet headers were normalized
- each course row was converted into a Python dictionary
- expected course catalog fields were present
- processed records were saved as JSON

The Stage 3 implementation added:

- `src/chroma_similarity_search/config.py`
- `src/chroma_similarity_search/xlsx_loader.py`
- `data/processed/course_catalog_records.json`

This prepares the project for the next stage, where the PDF course catalog will be reviewed as a document-style source.

## Next Stage

The next stage will focus on PDF ingestion.

In Stage 4, the project will prepare the secondary document-style source:

`data/source/school_course_catalog_synthetic.pdf`

The PDF ingestion stage will extract readable text from the course catalog PDF and prepare it for later comparison or document-style retrieval.