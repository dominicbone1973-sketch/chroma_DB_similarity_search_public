# 005 - Text Preparation and Chunking

## Stage Purpose

This stage prepares the structured course catalog records for later embedding and ChromaDB storage.

The goal is to convert each processed course record into a clean searchable document with useful metadata tags.

This stage does not create embeddings, ChromaDB collections, similarity search, or RAG responses yet.

## What Will Be Added

This stage adds Python code to load the processed XLSX course records from:

`data/processed/course_catalog_records.json`

The text preparation pipeline creates:

`data/processed/course_catalog_chunks.json`

Each prepared chunk includes:

- a stable chunk ID
- searchable document text
- metadata tags for later ChromaDB storage

The Stage 5 implementation adds:

`src/chroma_similarity_search/text_preparation.py`

The shared configuration file is also updated with:

`COURSE_CATALOG_CHUNKS_FILE`

## Chunking Strategy

The project uses a simple chunking strategy:

`one course record = one searchable chunk`

This is a good fit for this demo because the course records are short, structured, and already focused on a single topic.

Advanced chunking is not needed at this stage.

Keeping one course per chunk makes the project easier to understand and easier to explain as a portfolio piece.

## Metadata Tags

Each chunk includes metadata fields such as:

- `course_id`
- `course_title`
- `department`
- `grade_level`
- `source_type`
- `record_type`
- `similarity_space`

These metadata tags will help later stages explain and filter search results.

The planned similarity space is:

`cosine`

Cosine similarity is appropriate for this text-focused demo because it compares the meaning and direction of embedded text vectors rather than exact keyword matches.

## Why This Matters

A RAG system needs clean retrieval-ready text before embeddings are created.

This stage prepares the course catalog records so that later ChromaDB ingestion can be simple and reliable.

Good text preparation supports:

- better semantic search
- cleaner embeddings
- clearer retrieved results
- useful metadata filtering
- easier debugging
- better portfolio readability

For this school course catalog demo, the prepared chunks allow student-style questions to be matched against meaningful course descriptions.

## Stage Outcome

Stage 5 was completed successfully.

The text preparation pipeline confirmed:

- 12 course chunks were created
- each course became one searchable chunk
- each chunk includes an ID
- each chunk includes document text
- each chunk includes metadata tags
- cosine similarity is recorded as the planned similarity space

The processed output was saved to:

`data/processed/course_catalog_chunks.json`

The prepared chunks are now ready for ChromaDB collection storage.

## Next Stage

The next stage will focus on ChromaDB collection setup.

In Stage 6, the project will create the local ChromaDB collection:

`course_catalog`

The prepared course chunks will later be added to this collection with metadata and embeddings.