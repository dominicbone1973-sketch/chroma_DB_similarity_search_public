# 008 - Simple RAG Response

## Stage Purpose

This stage adds a simple RAG-style response layer to the school course catalog project.

The goal is to take retrieved course matches from ChromaDB similarity search and turn them into a readable recommendation-style response.

This stage demonstrates the response-generation part of a basic RAG workflow.

The response is grounded in retrieved course catalog context.

This stage does not use an external LLM.

## RAG Flow

The Stage 8 workflow is:

`student query`

to:

`ChromaDB similarity search`

to:

`retrieved course context`

to:

`filtered RAG context`

to:

`template-based recommendation response`

The Stage 8 file is:

`src/chroma_similarity_search/rag_response.py`

The generated output file is:

`data/processed/rag_response_results.json`

## Response Design

The response is generated using a Python template.

This keeps the project simple, explainable, and portfolio-friendly.

The response does not invent courses.

It only uses course records returned by similarity search.

The response includes:

- course title
- course ID
- department
- grade level
- similarity score
- match quality
- supporting course description
- recommended student profile

## Single-Course Responses

For focused queries, the response can return one main course recommendation.

Example query:

`I need help with essays, grammar, and citations.`

Expected main recommendation:

`English Composition`

This is useful when one retrieved course clearly answers the student’s question.

## Multi-Course Responses

For mixed-interest queries, the response can return more than one main course recommendation.

Example query:

`I like English and Biology.`

Expected main recommendations:

- `Biology 101`
- `English Composition`

This is important because a student query may include multiple valid interests.

The system should not force every query into a single-course answer.

## RAG Context Filtering

Stage 8 includes an additional filtering step before building the final response.

This is separate from the raw ChromaDB similarity search.

The reason for this filter is that broad words can sometimes produce weak false-positive matches.

Example query:

`I like biology and environmental science.`

Relevant courses:

- `Biology 101`
- `Environmental Science`

Possible weak broad-word match:

- `Computer Science Basics`

The word `science` can cause `Computer Science Basics` to appear in the raw retrieval results even when the student’s intent is biology and environment.

The Stage 8 RAG filter keeps the final answer focused by using:

- match quality
- similarity score
- direct query intent signals
- weak-match exclusion

This allows the raw retrieval results to remain inspectable while keeping the generated answer more useful.

## Report Structure

The Stage 8 JSON report includes:

- `stage`
- `query`
- `top_k`
- `min_similarity`
- `response_type`
- `answer_mode`
- `uses_external_llm`
- `raw_retrieved_context_count`
- `used_context_count`
- `excluded_context_count`
- `answer`
- `used_context`
- `excluded_context`
- `raw_retrieved_context`

This helps explain what the system retrieved, what it used, and what it excluded.

## Why This Matters

RAG systems should not only retrieve information.

They also need to decide which retrieved context is appropriate for the final response.

This stage shows that a simple RAG layer can:

- use retrieved ChromaDB results as grounding context
- create readable course recommendations
- support both focused and mixed-interest student questions
- avoid treating every query as a single-course recommendation
- reduce weak broad-word matches in the final answer
- keep raw retrieval output available for inspection

For a school course catalog assistant, this is important because students often describe interests in natural language rather than exact course titles.

## Data Quality Note

The quality of the response depends on the quality of the course catalog data.

The project currently uses structured XLSX course records as the primary source for search and response generation.

This supports cleaner retrieval, clearer metadata, and more reliable recommendations.

In a real school system, course descriptions, keywords, grade levels, and recommended student profiles would need regular review.

Data quality remains a fundamental principle for safe and useful school RAG systems.

## Stage Outcome

Stage 8 was completed successfully.

The project can now:

- accept a natural-language student query
- retrieve relevant courses from ChromaDB
- filter retrieved context for the final answer
- generate a simple recommendation-style RAG response
- support single-course and multi-course answers
- save the RAG response output as JSON

The Stage 8 output is saved to:

`data/processed/rag_response_results.json`

## Refactor Note

By the end of Stage 8, `rag_response.py` contains several responsibilities:

- formatting retrieved matches
- extracting fields from retrieved context
- filtering RAG context
- building single-course answers
- building multi-course answers
- creating the JSON report
- printing terminal output

This is acceptable for the current learning stage.

However, it is a good candidate for a Codex-assisted refactor before final documentation polish.

## Next Stage

The next stage is:

`Stage 9 - Synthetic Query Testing`

Before writing the final portfolio documentation, Stage 9 should begin with a Codex-assisted refactor checkpoint.

The refactor should keep the project simple while separating responsibilities more cleanly.

After the refactor, Stage 9 should test the system against multiple synthetic student queries.
