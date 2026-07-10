# src/chroma_similarity_search/text_preparation.py
#
# Purpose:
# Stage 5 text preparation and simple chunking for the school course catalog RAG demo.
#
# This file prepares processed XLSX course records for later embedding and ChromaDB storage.
# Each course record becomes one searchable document with metadata tags.
#
# Design choice:
# The course records are short and well structured, so this project uses one course per chunk.
# This keeps the demo easy to understand while still showing a realistic retrieval workflow.
#
# This stage does not create embeddings.
# This stage does not create a ChromaDB collection.
# This stage does not run similarity search.
#
# Run from the project root:
# python src/chroma_similarity_search/text_preparation.py


import json
import re
from typing import Any, Dict, List

from config import COURSE_CATALOG_RECORDS_FILE, COURSE_CATALOG_CHUNKS_FILE


def load_course_records() -> List[Dict[str, Any]]:
    """Load processed course records created by the XLSX ingestion stage."""
    if not COURSE_CATALOG_RECORDS_FILE.exists():
        raise FileNotFoundError(
            f"Processed course records file not found: {COURSE_CATALOG_RECORDS_FILE}"
        )

    return json.loads(COURSE_CATALOG_RECORDS_FILE.read_text(encoding="utf-8"))


def clean_text(value: Any) -> str:
    """Convert values into clean single-space text."""
    if value is None:
        return ""

    text = str(value).strip()
    text = re.sub(r"\s+", " ", text)

    return text


def build_course_document(course_record: Dict[str, Any]) -> str:
    """
    Build the searchable document text for one course.

    The document combines title, department, description, outcomes, keywords,
    and recommendation text into one retrieval-friendly string.
    """
    course_title = clean_text(course_record.get("course_title"))
    department = clean_text(course_record.get("department"))
    grade_level = clean_text(course_record.get("grade_level"))
    description = clean_text(course_record.get("description"))
    learning_outcomes = clean_text(course_record.get("learning_outcomes"))
    keywords = clean_text(course_record.get("keywords"))
    recommended_for = clean_text(course_record.get("recommended_for"))

    document_parts = [
        f"Course Title: {course_title}",
        f"Department: {department}",
        f"Grade Level: {grade_level}",
        f"Description: {description}",
        f"Learning Outcomes: {learning_outcomes}",
        f"Keywords: {keywords}",
        f"Recommended For: {recommended_for}",
    ]

    return "\n".join(part for part in document_parts if part.strip())


def build_chunk_id(course_record: Dict[str, Any]) -> str:
    """Create a stable chunk ID from the course ID."""
    course_id = clean_text(course_record.get("course_id")).lower()
    course_id = course_id.replace("-", "_")

    return f"course_{course_id}"


def build_metadata(course_record: Dict[str, Any]) -> Dict[str, str]:
    """
    Build metadata tags for later ChromaDB storage and filtering.

    Metadata helps explain the retrieved results and can support filtering later.
    """
    return {
        "course_id": clean_text(course_record.get("course_id")),
        "course_title": clean_text(course_record.get("course_title")),
        "department": clean_text(course_record.get("department")),
        "grade_level": clean_text(course_record.get("grade_level")),
        "source_type": "xlsx",
        "record_type": "course_catalog",
        "similarity_space": "cosine",
    }


def prepare_course_chunks(course_records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Convert course records into embedding-ready chunks.

    Each output chunk contains:
    - id: stable ID for ChromaDB
    - document: searchable course text
    - metadata: filterable tags
    """
    chunks = []

    for course_record in course_records:
        chunk = {
            "id": build_chunk_id(course_record),
            "document": build_course_document(course_record),
            "metadata": build_metadata(course_record),
        }

        chunks.append(chunk)

    return chunks


def validate_chunks(chunks: List[Dict[str, Any]]) -> None:
    """Validate that chunks have the fields needed for ChromaDB ingestion."""
    if not chunks:
        raise ValueError("No chunks were prepared.")

    required_fields = ["id", "document", "metadata"]

    for chunk in chunks:
        for field in required_fields:
            if field not in chunk:
                raise ValueError(f"Chunk is missing required field: {field}")

        if not chunk["id"]:
            raise ValueError("Chunk has an empty ID.")

        if not chunk["document"]:
            raise ValueError(f"Chunk {chunk['id']} has an empty document.")

        if not isinstance(chunk["metadata"], dict):
            raise ValueError(f"Chunk {chunk['id']} metadata must be a dictionary.")


def save_chunks(chunks: List[Dict[str, Any]]) -> None:
    """Save embedding-ready course chunks as JSON."""
    COURSE_CATALOG_CHUNKS_FILE.parent.mkdir(parents=True, exist_ok=True)

    COURSE_CATALOG_CHUNKS_FILE.write_text(
        json.dumps(chunks, indent=4),
        encoding="utf-8",
    )


def print_summary(chunks: List[Dict[str, Any]]) -> None:
    """Print a simple Stage 5 summary."""
    print("\nStage 5 - Text Preparation and Chunking")
    print("=" * 45)
    print(f"Input file: {COURSE_CATALOG_RECORDS_FILE}")
    print(f"Output file: {COURSE_CATALOG_CHUNKS_FILE}")
    print(f"Chunks prepared: {len(chunks)}")
    print("Chunking strategy: one course record per chunk")
    print("Similarity space planned: cosine")

    print("\nSample Chunk")
    print("-" * 20)
    sample = chunks[0]
    print(f"ID: {sample['id']}")
    print(f"Metadata: {sample['metadata']}")
    print("\nDocument Preview:")
    print(sample["document"][:700])


def main() -> None:
    """Run the Stage 5 text preparation pipeline."""
    course_records = load_course_records()
    chunks = prepare_course_chunks(course_records)
    validate_chunks(chunks)
    save_chunks(chunks)
    print_summary(chunks)


if __name__ == "__main__":
    main()