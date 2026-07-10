# src/chroma_similarity_search/pdf_loader.py
#
# Purpose:
# Stage 4 PDF ingestion pipeline for the school course catalog RAG demo.
#
# This file extracts readable text from the synthetic course catalog PDF.
# The PDF is treated as a secondary document-style source.
#
# This stage does not create embeddings.
# This stage does not create a ChromaDB collection.
# This stage does not run similarity search.
#
# Run from the project root:
# python src/chroma_similarity_search/pdf_loader.py


import json
from typing import Any, Dict, List

from pypdf import PdfReader

from config import PDF_SOURCE_FILE, PDF_TEXT_OUTPUT_FILE


def validate_pdf_source_file() -> None:
    """Check that the PDF source file exists before extraction begins."""
    if not PDF_SOURCE_FILE.exists():
        raise FileNotFoundError(f"PDF source file not found: {PDF_SOURCE_FILE}")


def clean_pdf_text(text: str) -> str:
    """Clean extracted PDF text while keeping the process simple and explainable."""
    if not text:
        return ""

    cleaned_lines = []

    for line in text.splitlines():
        cleaned_line = " ".join(line.strip().split())

        if cleaned_line:
            cleaned_lines.append(cleaned_line)

    return "\n".join(cleaned_lines)


def extract_pdf_pages() -> List[Dict[str, Any]]:
    """
    Extract text from each PDF page.

    Each page is stored as a dictionary with page number, text, and character count.
    """
    validate_pdf_source_file()

    reader = PdfReader(str(PDF_SOURCE_FILE))
    extracted_pages = []

    for page_index, page in enumerate(reader.pages, start=1):
        raw_text = page.extract_text() or ""
        cleaned_text = clean_pdf_text(raw_text)

        page_record = {
            "page_number": page_index,
            "text": cleaned_text,
            "character_count": len(cleaned_text),
        }

        extracted_pages.append(page_record)

    return extracted_pages


def build_pdf_ingestion_output(pages: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Build the final PDF ingestion output.

    The output includes metadata, page-level text, and combined full text.
    """
    combined_text = "\n\n".join(page["text"] for page in pages if page["text"])

    return {
        "stage": "004_pdf_ingestion_pipeline",
        "source_file": str(PDF_SOURCE_FILE),
        "output_file": str(PDF_TEXT_OUTPUT_FILE),
        "source_type": "pdf",
        "role": "secondary_document_style_source",
        "page_count": len(pages),
        "total_character_count": len(combined_text),
        "pages": pages,
        "combined_text": combined_text,
    }


def save_pdf_output(pdf_output: Dict[str, Any]) -> None:
    """Save extracted PDF text to the processed data folder as JSON."""
    PDF_TEXT_OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    PDF_TEXT_OUTPUT_FILE.write_text(
        json.dumps(pdf_output, indent=4),
        encoding="utf-8",
    )


def print_pdf_ingestion_summary(pdf_output: Dict[str, Any]) -> None:
    """Print a simple terminal summary for Stage 4."""
    print("\nStage 4 - PDF Ingestion Pipeline")
    print("=" * 40)
    print(f"Source file: {PDF_SOURCE_FILE}")
    print(f"Processed output: {PDF_TEXT_OUTPUT_FILE}")
    print(f"Pages extracted: {pdf_output['page_count']}")
    print(f"Total characters extracted: {pdf_output['total_character_count']}")

    print("\nPage Summary")
    print("-" * 20)

    for page in pdf_output["pages"]:
        print(f"Page {page['page_number']}: {page['character_count']} characters")

    print("\nText Preview")
    print("-" * 20)
    print(pdf_output["combined_text"][:500])


def main() -> None:
    """Run the Stage 4 PDF ingestion pipeline."""
    pages = extract_pdf_pages()
    pdf_output = build_pdf_ingestion_output(pages)
    save_pdf_output(pdf_output)
    print_pdf_ingestion_summary(pdf_output)


if __name__ == "__main__":
    main()