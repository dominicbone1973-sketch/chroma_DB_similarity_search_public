# src/chroma_similarity_search/xlsx_loader.py
#
# Purpose:
# Stage 3 XLSX ingestion pipeline for the school course catalog RAG demo.
#
# This file loads structured course catalog records from the XLSX source file.
# It converts spreadsheet rows into clean Python dictionaries and saves them
# as a processed JSON file.
#
# This stage does not create embeddings.
# This stage does not create a ChromaDB collection.
# This stage does not run similarity search.
#
# Run from the project root:
# python src/chroma_similarity_search/xlsx_loader.py


import json
from typing import Any, Dict, List

from openpyxl import load_workbook

from config import XLSX_SOURCE_FILE, COURSE_CATALOG_RECORDS_FILE, EXPECTED_COURSE_FIELDS


def normalize_header(header: Any) -> str:
    """Convert a spreadsheet column header into a clean lowercase field name."""
    if header is None:
        return ""

    return str(header).strip().lower().replace(" ", "_")


def clean_cell_value(value: Any) -> str:
    """Convert spreadsheet cell values into clean strings."""
    if value is None:
        return ""

    return str(value).strip()


def validate_source_file() -> None:
    """Check that the XLSX source file exists before loading records."""
    if not XLSX_SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"XLSX source file not found: {XLSX_SOURCE_FILE}"
        )


def load_xlsx_rows() -> List[Dict[str, str]]:
    """
    Load rows from the XLSX course catalog file.

    Each row becomes one dictionary where the keys are normalized column names.
    """
    validate_source_file()

    workbook = load_workbook(
        filename=XLSX_SOURCE_FILE,
        read_only=True,
        data_only=True,
    )

    worksheet = workbook.active
    rows = list(worksheet.iter_rows(values_only=True))

    if not rows:
        raise ValueError("The XLSX file is empty and contains no rows.")

    headers = [normalize_header(header) for header in rows[0]]
    data_rows = rows[1:]

    course_records = []

    for row in data_rows:
        # Skip completely empty rows.
        if all(cell is None or str(cell).strip() == "" for cell in row):
            continue

        record = {}

        for header, value in zip(headers, row):
            if header:
                record[header] = clean_cell_value(value)

        course_records.append(record)

    return course_records


def validate_course_records(course_records: List[Dict[str, str]]) -> None:
    """
    Validate that loaded course records contain the expected fields.

    This keeps ingestion predictable before later embedding and ChromaDB stages.
    """
    if not course_records:
        raise ValueError("No course records were loaded from the XLSX file.")

    first_record = course_records[0]
    missing_fields = [
        field for field in EXPECTED_COURSE_FIELDS if field not in first_record
    ]

    if missing_fields:
        raise ValueError(
            f"Loaded course records are missing expected fields: {missing_fields}"
        )


def save_course_records(course_records: List[Dict[str, str]]) -> None:
    """Save processed course records as a JSON file."""
    COURSE_CATALOG_RECORDS_FILE.parent.mkdir(parents=True, exist_ok=True)

    COURSE_CATALOG_RECORDS_FILE.write_text(
        json.dumps(course_records, indent=4),
        encoding="utf-8",
    )


def print_ingestion_summary(course_records: List[Dict[str, str]]) -> None:
    """Print a simple summary of the XLSX ingestion stage."""
    print("\nStage 3 - XLSX Ingestion Pipeline")
    print("=" * 40)
    print(f"Source file: {XLSX_SOURCE_FILE}")
    print(f"Processed output: {COURSE_CATALOG_RECORDS_FILE}")
    print(f"Course records loaded: {len(course_records)}")

    print("\nSample record:")
    print("-" * 20)

    sample_record = course_records[0]

    print(f"Course ID: {sample_record.get('course_id')}")
    print(f"Course Title: {sample_record.get('course_title')}")
    print(f"Department: {sample_record.get('department')}")
    print(f"Grade Level: {sample_record.get('grade_level')}")


def main() -> None:
    """Run the Stage 3 XLSX ingestion pipeline."""
    course_records = load_xlsx_rows()
    validate_course_records(course_records)
    save_course_records(course_records)
    print_ingestion_summary(course_records)


if __name__ == "__main__":
    main()