# 001 - Folder Creation and Raw Data Ingestion

## Stage Purpose

This stage establishes the initial project folder structure and adds the raw synthetic school course catalog files.

## What Was Added

- Basic project folders
- Source data folder
- Synthetic course catalog XLSX file
- Synthetic course catalog PDF file
- Placeholder folders for documentation, processed data, source code, and tests

## Why This Matters

A RAG system depends heavily on the quality and organization of ingested data.

Before building ChromaDB collections, embeddings, or similarity search, the project needs a clean source data location and a clear repo structure.

## Source Files

- `data/source/school_course_catalog_synthetic.xlsx`
- `data/source/school_course_catalog_synthetic.pdf`

## Next Stage

Review the source data quality and define the ingestion strategy.
