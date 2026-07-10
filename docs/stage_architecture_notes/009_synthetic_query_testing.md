# 009 - Synthetic Query Testing

## Stage Purpose

This stage adds synthetic query testing to the school course catalog RAG demo.

The goal is to test the retrieval and response pipeline against realistic student-style queries before final portfolio documentation.

This stage checks whether the system can handle:

- focused subject queries
- mixed-interest queries
- broad-word false positives
- course recommendation-style questions
- metadata-supported responses

## Stage 9A - Baseline Before Refactor

The first part of Stage 9 was completed before the planned refactor.

This created a baseline result set.

The baseline confirmed how the current system behaved before code was reorganized.

This made the refactor safer because the same tests could be run again afterward.

The workflow was:

`baseline query testing`

to:

`Codex-assisted refactor checkpoint`

to:

`post-refactor query testing`

The goal was to confirm that the refactor improved code organization without changing expected system behavior.

## Test Runner

The synthetic query test runner is:

`src/chroma_similarity_search/synthetic_query_testing.py`

The generated test report is:

`data/processed/synthetic_query_test_results.json`

The test runner uses the RAG pipeline to:

1. run a student query through ChromaDB similarity search
2. format retrieved course matches
3. filter retrieved context for the final RAG answer
4. build a simple template-based response
5. compare used course IDs against expected course IDs
6. compare excluded course IDs against expected exclusions
7. save the results as JSON

## Baseline Test Phase

The baseline test report was marked as:

`baseline_before_refactor`

This meant the test results represented the system before the planned Stage 9 refactor.

At that point, the synthetic query test runner imported RAG helper functions from:

`rag_response.py`

After refactoring, those helper functions were moved into clearer files:

- `rag_context.py`
- `rag_answer_builder.py`

The tests were then rerun to confirm the same behavior still worked.

## Stage 9B - Refactor Checkpoint

After baseline synthetic query testing, the project went through a Codex-assisted refactor checkpoint.

The main refactor candidate was:

`src/chroma_similarity_search/rag_response.py`

Before refactoring, this file handled too many responsibilities:

- match formatting
- query tokenization
- query intent detection
- context filtering
- answer generation
- command-line argument parsing
- report generation
- JSON saving
- terminal output

The refactor split this logic into clearer files.

The refactored structure is:

- `rag_context.py`
- `rag_answer_builder.py`
- `rag_response.py`
- `synthetic_query_testing.py`

The purpose of the refactor was to improve maintainability without changing behavior.

## Refactored Module Responsibilities

### `rag_context.py`

This file handles RAG context management.

It is responsible for:

- broad query term handling
- formatting raw similarity search results
- extracting fields from course document text
- tokenizing query terms
- detecting direct query intent signals
- reranking selected results
- filtering weak broad-word false positives

This is where the important filtering rule lives:

Broad words alone, such as `science`, should not prove that a course is relevant.

This prevents weak matches such as `Computer Science Basics` from appearing in the final answer for biology and environmental science queries.

### `rag_answer_builder.py`

This file handles answer generation.

It is responsible for:

- building single-course recommendation answers
- building multi-course recommendation answers
- routing to the correct answer format

It does not retrieve data.

It does not filter matches.

It does not save reports.

It only turns selected course context into readable template-based responses.

### `rag_response.py`

This file now acts as the orchestration layer.

It is responsible for:

- parsing command-line arguments
- running similarity search
- calling context formatting and filtering
- calling the answer builder
- building the JSON report
- saving the JSON report
- printing terminal output

### `synthetic_query_testing.py`

This file was updated to use the refactored helper modules.

It now imports:

- `build_simple_answer()` from `rag_answer_builder.py`
- `format_course_match()` from `rag_context.py`
- `filter_matches_for_rag_response()` from `rag_context.py`

This means the test runner validates the same logic used by the main RAG response pipeline.

## Post-Refactor Validation

After the refactor, the synthetic query tests were rerun.

The post-refactor test run confirmed that expected behavior was preserved.

The validation checked that:

- focused queries still return the expected course
- mixed-interest queries still return multiple relevant courses
- weak broad-word false positives are still excluded from the final RAG answer
- raw retrieval and used context remain inspectable
- the generated JSON report is still saved correctly

The most important regression test was:

`I like biology and environmental science.`

Expected used courses:

- `SCI-101 - Biology 101`
- `SCI-205 - Environmental Science`

Expected excluded course:

- `CS-101 - Computer Science Basics`

This test confirms that the refactor preserved the RAG context filtering behavior.

## Synthetic Test Cases

The test set includes focused and mixed-interest student queries.

### Focused English Query

Query:

`I need help with essays, grammar, and citations.`

Expected course:

`ENG-101 - English Composition`

### Mixed English and Biology Query

Query:

`I like English and Biology.`

Expected courses:

- `ENG-101 - English Composition`
- `SCI-101 - Biology 101`

### Biology and Environmental Science Query

Query:

`I like biology and environmental science.`

Expected courses:

- `SCI-101 - Biology 101`
- `SCI-205 - Environmental Science`

Expected not to use:

`CS-101 - Computer Science Basics`

This test checks that the word `science` does not cause a weak broad-word match to appear in the final RAG answer.

### Focused Computer Science Query

Query:

`I want to learn coding, debugging, algorithms, and apps.`

Expected course:

`CS-101 - Computer Science Basics`

### Focused Environmental Science Query

Query:

`I want to learn about ecosystems, climate, conservation, and pollution.`

Expected course:

`SCI-205 - Environmental Science`

### Focused Statistics Query

Query:

`I want to learn about statistics, charts, data, and probability.`

Expected course:

`MATH-205 - Statistics and Data Literacy`

### Focused Business Query

Query:

`I am interested in business, money, entrepreneurship, and starting a company.`

Expected course:

`BUS-101 - Business Studies`

### Focused Health Query

Query:

`I want to learn about nutrition, exercise, wellness, and health careers.`

Expected course:

`HEALTH-101 - Health Science`

### Focused Art Query

Query:

`I like drawing, design, creativity, and visual projects.`

Expected course:

`ART-101 - Art and Design`

### Focused History Query

Query:

`I want to learn about civilizations, revolutions, culture, and global events.`

Expected course:

`HIST-101 - World History`

## Post-Refactor Test Results

After the refactor, all 10 synthetic query tests passed.

| Test Query Focus | Expected Result | Status |
| --- | --- | --- |
| essays, grammar, citations | `ENG-101` | PASS |
| English and Biology | `ENG-101`, `SCI-101` | PASS |
| biology and environmental science | `SCI-101`, `SCI-205`, excluding `CS-101` | PASS |
| coding, debugging, algorithms | `CS-101` | PASS |
| ecosystems, climate, conservation | `SCI-205` | PASS |
| statistics, charts, data, probability | `MATH-205` | PASS |
| business, money, entrepreneurship | `BUS-101` | PASS |
| nutrition, exercise, wellness | `HEALTH-101` | PASS |
| drawing, design, creativity | `ART-101` | PASS |
| civilizations, revolutions, culture | `HIST-101` | PASS |

Result:

`10/10 tests passed`

## Report Structure

The generated JSON report includes:

- `stage`
- `test_phase`
- `test_count`
- `passed_count`
- `failed_count`
- `all_tests_passed`
- `results`

Each result includes:

- `test_id`
- `query`
- `top_k`
- `min_similarity`
- `passed`
- `notes`
- `expected_course_ids`
- `expected_not_used_course_ids`
- `raw_course_ids`
- `used_course_ids`
- `excluded_course_ids`
- `raw_retrieved_context_count`
- `used_context_count`
- `excluded_context_count`
- `answer_preview`

This makes the test output inspectable.

It shows not only whether the expected course appeared, but also which raw matches were retrieved and which matches were excluded from the final response.

## Why This Matters

Synthetic query testing helps check whether a RAG-style course assistant behaves as expected.

It is especially useful before refactoring because it provides a baseline.

Without a baseline, it would be harder to tell whether a refactor changed system behavior.

This stage also supports portfolio quality by showing that the project is not only built, but tested against realistic user questions.

The workflow used here was:

`build`

to:

`test baseline behavior`

to:

`refactor`

to:

`retest behavior`

This is a professional development pattern.

## Data Quality Note

The quality of the test results depends on the quality of the course catalog records.

The current synthetic data is intentionally clean and structured.

In a real school system, test cases should be reviewed against:

- current course descriptions
- approved course titles
- grade-level rules
- department ownership
- student support policies
- accessibility and fairness requirements

Data quality remains a fundamental principle for safe and useful school RAG systems.

## Stage Outcome

Stage 9 synthetic query testing and post-refactor validation were completed successfully.

The project now has a repeatable test runner that can evaluate retrieval and RAG response behavior.

The test output is saved to:

`data/processed/synthetic_query_test_results.json`

The test results confirmed:

- all 10 synthetic query tests passed
- the refactor preserved expected behavior
- focused queries returned expected courses
- mixed-interest queries returned multiple relevant courses
- weak broad-word false positives were excluded from the final answer
- raw retrieval output remained inspectable

## Next Step

The next stage is:

`Stage 10 - Portfolio Documentation Polish`

Before final polish, the architecture diagram should be updated to show the post-refactor RAG flow.

The final documentation should explain:

- source data flow
- processed data flow
- ChromaDB collection setup
- similarity search
- RAG context filtering
- template-based response generation
- synthetic query testing
- data quality principles for school RAG systems