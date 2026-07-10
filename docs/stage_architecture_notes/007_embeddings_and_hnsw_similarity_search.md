# 007 - Embeddings and HNSW Similarity Search

## Stage Purpose

This stage adds similarity search to the school course catalog RAG demo.

The goal is to query the existing ChromaDB `course_catalog` collection using natural-language student questions and return the most relevant course matches.

This stage demonstrates the retrieval part of a RAG system.

This stage does not create a final RAG response yet.

## What Will Be Added

This stage adds the similarity search file:

`src/chroma_similarity_search/similarity_search.py`

The search pipeline connects to the local ChromaDB collection:

`course_catalog`

It allows a user to enter a natural-language query such as:

`I need help with essays, grammar, and citations.`

or:

`I like English and Biology.`

The pipeline returns:

- ranked course matches
- ChromaDB distance values
- readable similarity scores
- match quality labels
- course metadata
- document previews

The latest search report is saved to:

`data/processed/similarity_search_results.json`

The shared configuration file is also updated with:

`SIMILARITY_SEARCH_RESULTS_FILE`

## Search Design

The project uses ChromaDB for similarity search.

The `course_catalog` collection was configured with:

`hnsw:space = cosine`

Cosine similarity is used because this project compares the meaning of text through embeddings.

ChromaDB uses HNSW indexing internally to support efficient vector search.

## Match Filtering

The search pipeline uses a configurable minimum similarity threshold.

This prevents weak or unrelated results from being displayed only because a user requested multiple results with `top_k`.

The default minimum similarity is:

`0.30`

This value is intentionally moderate.

It supports both:

- single-topic queries
- mixed-interest queries

For example, a focused query such as:

`I need help with essays, grammar, and citations.`

should strongly match:

`English Composition`

A double-topic query such as:

`I like English and Biology.`

can reasonably return both:

- `Biology 101`
- `English Composition`

## Metadata Returned

Each search result includes metadata from the prepared course chunks:

- `course_id`
- `course_title`
- `department`
- `grade_level`
- `source_type`
- `record_type`
- `similarity_space`

This metadata makes the results easier to explain and inspect.

It also prepares the project for later filtering or RAG response generation.

## Why This Matters

Similarity search is the core retrieval step in a RAG system.

Before a system can generate a grounded answer, it needs to retrieve relevant context.

This stage proves that the project can:

- connect to the ChromaDB collection
- embed a natural-language query
- search against embedded course records
- return relevant course matches
- include metadata for explainability
- save the search output for inspection

For a school course catalog assistant, this allows students to search using normal language instead of exact course titles or keywords.

## Stage Outcome

Stage 7 was completed successfully.

The similarity search pipeline confirmed:

- the ChromaDB `course_catalog` collection can be queried
- natural-language student questions return relevant course matches
- cosine similarity is being used
- HNSW vector search is being used through ChromaDB
- metadata is returned with each result
- weak matches can be filtered with a minimum similarity threshold
- double-topic queries can return multiple relevant courses

The latest similarity search output was saved to:

`data/processed/similarity_search_results.json`

## Next Stage

The next stage will focus on building a simple RAG-style response.

In Stage 8, the project will use retrieved course matches as context and generate a simple recommendation-style answer.

The goal will be to show how retrieved results can support a grounded response.
