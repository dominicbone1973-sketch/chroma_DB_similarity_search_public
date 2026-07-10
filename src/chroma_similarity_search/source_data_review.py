# src/chroma_similarity_search/source_data_review.py
#
# Purpose:
# Stage 2 source data quality review for the school course catalog RAG demo.
#
# This file checks the raw source files before ingestion begins.
# It does not create embeddings.
# It does not create a ChromaDB collection.
# It does not run similarity search.
#
# The goal is to confirm that the raw XLSX and PDF files exist,
# are readable, and are suitable for the next stage of the project.
#
# Run from the project root:
# python src/chroma_similarity_search/source_data_review.py


from pathlib import Path
import json
from typing import Any, Dict, List


# Third-party imports used only for basic file inspection.
# openpyxl reads the XLSX file.
# pypdf reads the PDF file.
from openpyxl import load_workbook
from pypdf import PdfReader


# Locate the project root from this file.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define source and processed data folders.
SOURCE_DIR = PROJECT_ROOT / "data" / "source"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

# Define the expected raw source files.
XLSX_SOURCE_FILE = SOURCE_DIR / "school_course_catalog_synthetic.xlsx"
PDF_SOURCE_FILE = SOURCE_DIR / "school_course_catalog_synthetic.pdf"

# Define the output review report.
REVIEW_REPORT_FILE = PROCESSED_DIR / "source_data_quality_review.json"


# Expected fields for the structured course catalog.
# These fields help later stages create clean text records for embeddings.
EXPECTED_XLSX_FIELDS = [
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


def normalize_header(header: Any) -> str:
    """Convert a spreadsheet header into a consistent lowercase format."""
    if header is None:
        return ""

    return str(header).strip().lower().replace(" ", "_")


def get_file_summary(file_path: Path) -> Dict[str, Any]:
    """Return basic information about a source file."""
    exists = file_path.exists()

    return {
        "file_name": file_path.name,
        "file_path": str(file_path),
        "exists": exists,
        "size_kb": round(file_path.stat().st_size / 1024, 2) if exists else 0,
    }


def review_xlsx_file(file_path: Path) -> Dict[str, Any]:
    """Review the XLSX course catalog file for basic structure and quality."""
    file_summary = get_file_summary(file_path)

    if not file_path.exists():
        return {
            "file_summary": file_summary,
            "status": "missing",
            "issues": ["XLSX source file was not found."],
        }

    workbook = load_workbook(file_path, read_only=True, data_only=True)
    worksheet = workbook.active

    rows = list(worksheet.iter_rows(values_only=True))

    if not rows:
        return {
            "file_summary": file_summary,
            "status": "empty",
            "issues": ["XLSX source file exists but contains no rows."],
        }

    raw_headers = list(rows[0])
    normalized_headers = [normalize_header(header) for header in raw_headers]

    data_rows = rows[1:]

    empty_row_count = 0

    for row in data_rows:
        if all(cell is None or str(cell).strip() == "" for cell in row):
            empty_row_count += 1

    missing_fields = [
        field for field in EXPECTED_XLSX_FIELDS if field not in normalized_headers
    ]

    issues = []

    if missing_fields:
        issues.append(f"Missing expected fields: {missing_fields}")

    if empty_row_count > 0:
        issues.append(f"Empty data rows found: {empty_row_count}")

    if len(data_rows) == 0:
        issues.append("No course records found after the header row.")

    status = "ready_for_stage_3" if not issues else "review_needed"

    return {
        "file_summary": file_summary,
        "status": status,
        "worksheet_name": worksheet.title,
        "total_rows_including_header": len(rows),
        "course_record_count": len(data_rows) - empty_row_count,
        "raw_headers": [str(header) if header is not None else "" for header in raw_headers],
        "normalized_headers": normalized_headers,
        "missing_expected_fields": missing_fields,
        "empty_row_count": empty_row_count,
        "issues": issues,
    }


def review_pdf_file(file_path: Path) -> Dict[str, Any]:
    """Review the PDF course catalog file for basic readability."""
    file_summary = get_file_summary(file_path)

    if not file_path.exists():
        return {
            "file_summary": file_summary,
            "status": "missing",
            "issues": ["PDF source file was not found."],
        }

    reader = PdfReader(str(file_path))
    page_count = len(reader.pages)

    extracted_text = ""

    for page in reader.pages:
        page_text = page.extract_text() or ""
        extracted_text += page_text + "\n"

    extracted_text = extracted_text.strip()

    issues = []

    if page_count == 0:
        issues.append("PDF source file has zero pages.")

    if len(extracted_text) == 0:
        issues.append("PDF text extraction returned no readable text.")

    status = "ready_for_future_pdf_stage" if not issues else "review_needed"

    return {
        "file_summary": file_summary,
        "status": status,
        "page_count": page_count,
        "extracted_text_character_count": len(extracted_text),
        "text_preview": extracted_text[:500],
        "issues": issues,
    }


def build_source_data_review() -> Dict[str, Any]:
    """Build the complete Stage 2 source data quality review."""
    xlsx_review = review_xlsx_file(XLSX_SOURCE_FILE)
    pdf_review = review_pdf_file(PDF_SOURCE_FILE)

    return {
        "stage": "002_source_data_quality_review",
        "project": "ChromaDB Course Catalog Similarity Search",
        "purpose": (
            "Review raw school course catalog source files before ingestion, "
            "embedding, ChromaDB collection creation, and similarity search."
        ),
        "source_files": {
            "xlsx": xlsx_review,
            "pdf": pdf_review,
        },
        "data_quality_decision": {
            "primary_source": "school_course_catalog_synthetic.xlsx",
            "secondary_source": "school_course_catalog_synthetic.pdf",
            "reason": (
                "The XLSX file provides structured course records for the first ingestion stage. "
                "The PDF file provides a realistic document-style source for a later ingestion stage."
            ),
            "target_collection_name": "course_catalog",
        },
    }


def save_review_report(review: Dict[str, Any]) -> None:
    """Save the Stage 2 review report as a JSON file."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    REVIEW_REPORT_FILE.write_text(
        json.dumps(review, indent=4),
        encoding="utf-8",
    )


def print_review_summary(review: Dict[str, Any]) -> None:
    """Print a simple readable summary in the terminal."""
    xlsx = review["source_files"]["xlsx"]
    pdf = review["source_files"]["pdf"]

    print("\nStage 2 - Source Data Quality Review")
    print("=" * 45)

    print("\nXLSX Source File")
    print("-" * 25)
    print(f"File: {xlsx['file_summary']['file_name']}")
    print(f"Exists: {xlsx['file_summary']['exists']}")
    print(f"Size KB: {xlsx['file_summary']['size_kb']}")
    print(f"Status: {xlsx['status']}")
    print(f"Course records: {xlsx.get('course_record_count', 'N/A')}")
    print(f"Headers: {xlsx.get('normalized_headers', [])}")

    if xlsx.get("issues"):
        print(f"Issues: {xlsx['issues']}")
    else:
        print("Issues: None")

    print("\nPDF Source File")
    print("-" * 25)
    print(f"File: {pdf['file_summary']['file_name']}")
    print(f"Exists: {pdf['file_summary']['exists']}")
    print(f"Size KB: {pdf['file_summary']['size_kb']}")
    print(f"Status: {pdf['status']}")
    print(f"Pages: {pdf.get('page_count', 'N/A')}")
    print(f"Extracted text characters: {pdf.get('extracted_text_character_count', 'N/A')}")

    if pdf.get("issues"):
        print(f"Issues: {pdf['issues']}")
    else:
        print("Issues: None")

    print("\nStage 2 Decision")
    print("-" * 25)
    print(f"Primary source: {review['data_quality_decision']['primary_source']}")
    print(f"Secondary source: {review['data_quality_decision']['secondary_source']}")
    print(f"Target ChromaDB collection: {review['data_quality_decision']['target_collection_name']}")

    print(f"\nReview report saved to: {REVIEW_REPORT_FILE}")


def main() -> None:
    """Run the Stage 2 source data quality review."""
    review = build_source_data_review()
    save_review_report(review)
    print_review_summary(review)


if __name__ == "__main__":
    main()