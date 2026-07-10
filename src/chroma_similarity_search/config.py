# src/chroma_similarity_search/config.py
#
# Purpose:
# Central configuration file for the ChromaDB Course Catalog RAG demo.
#
# This file stores the main project paths, source file names, processed file names,
# and ChromaDB collection settings used across the project.
#
# Keeping these values in one place makes the project easier to maintain,
# easier to explain, and easier to update later.


from pathlib import Path


# Locate the project root.
# This file lives in:
# src/chroma_similarity_search/config.py
#
# parents[2] moves up to the project root:
# chroma_DB_similarity_search/
PROJECT_ROOT = Path(__file__).resolve().parents[2]


# Main project folders.
DATA_DIR = PROJECT_ROOT / "data"
SOURCE_DATA_DIR = DATA_DIR / "source"
PROCESSED_DATA_DIR = DATA_DIR / "processed"


# Raw source files.
XLSX_SOURCE_FILE = SOURCE_DATA_DIR / "school_course_catalog_synthetic.xlsx"
PDF_SOURCE_FILE = SOURCE_DATA_DIR / "school_course_catalog_synthetic.pdf"


# Processed output files.
SOURCE_DATA_REVIEW_FILE = PROCESSED_DATA_DIR / "source_data_quality_review.json"
COURSE_CATALOG_RECORDS_FILE = PROCESSED_DATA_DIR / "course_catalog_records.json"
PDF_TEXT_OUTPUT_FILE = PROCESSED_DATA_DIR / "course_catalog_pdf_text.json"
COURSE_CATALOG_CHUNKS_FILE = PROCESSED_DATA_DIR / "course_catalog_chunks.json"
CHROMA_COLLECTION_REPORT_FILE = PROCESSED_DATA_DIR / "chroma_collection_report.json"
SIMILARITY_SEARCH_RESULTS_FILE = PROCESSED_DATA_DIR / "similarity_search_results.json"
RAG_RESPONSE_RESULTS_FILE = PROCESSED_DATA_DIR / "rag_response_results.json"
SYNTHETIC_QUERY_TEST_RESULTS_FILE = PROCESSED_DATA_DIR / "synthetic_query_test_results.json"


# ChromaDB settings.
# These will be used in later stages when we create the vector database.
CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"
CHROMA_COLLECTION_NAME = "course_catalog"


# Expected XLSX fields from the synthetic course catalog.
EXPECTED_COURSE_FIELDS = [
    "course_id",
    "course_title",
    "department",
    "grade_level",
    "description",
    "learning_outcomes",
    "keywords",
    "recommended_for",
    "data_quality_note",
    "last_reviewed",
]





