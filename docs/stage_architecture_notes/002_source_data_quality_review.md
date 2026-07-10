# 002 - Source Data Quality Review

## Stage Purpose

This stage reviews the quality, structure, and usefulness of the synthetic school course catalog data before ingestion begins.

The goal is to confirm that the source data is suitable for a basic/intermediate RAG and similarity search demo.

This stage does not add Python code yet. It documents the data quality thinking behind the project.

## What Will Be Added

This stage documents the source data review for the two raw source files:

- `data/source/school_course_catalog_synthetic.xlsx`
- `data/source/school_course_catalog_synthetic.pdf`

The review focuses on whether the files are:

- clear enough for semantic search
- structured enough for ingestion
- useful for student-style course recommendation questions
- simple enough for a portfolio project
- realistic enough to represent school course catalog data

The XLSX file will be treated as the primary structured source.

The PDF file will be treated as the secondary document-style source.

The first ChromaDB collection will be named:

`course_catalog`

## Why This Matters

A RAG system depends heavily on the quality of the data it retrieves.

If the source data is unclear, inconsistent, duplicated, outdated, or poorly organized, then embeddings and ChromaDB similarity search will not produce strong results.

For a school course catalog assistant, good source data helps the system answer questions like:

- What course should I take if I like coding?
- Which class teaches ecosystems and the environment?
- I need help improving my essay writing.

The source data should support useful fields such as:

- `course_id`
- `course_title`
- `department`
- `grade_level`
- `description`
- `learning_outcomes`
- `keywords`
- `recommendation_for`

These fields will later help create meaningful text records for embedding and retrieval.

This stage shows an important AI engineering principle:

Better source data leads to better retrieval.  
Better retrieval leads to better RAG responses.

## Stage Outcome

Stage 2 was completed successfully.

The source data review confirmed:

- the XLSX source file exists
- the PDF source file exists
- the XLSX file contains 12 course records
- the expected course catalog fields are present
- the PDF contains readable extracted text
- both source files are suitable for the next project stages

The generated review report was saved to:

`data/processed/source_data_quality_review.json`

The XLSX file is ready for Stage 3 ingestion.

The PDF file is ready for a later PDF ingestion stage.

## Next Stage

The next stage will begin the XLSX ingestion pipeline.

In Stage 3, the project will add Python code to load structured course records from:

`data/source/school_course_catalog_synthetic.xlsx`

The loaded records will later be cleaned, prepared for embeddings, and stored in the ChromaDB `course_catalog` collection.