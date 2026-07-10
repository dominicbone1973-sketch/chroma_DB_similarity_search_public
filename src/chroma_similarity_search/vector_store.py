# src/chroma_similarity_search/vector_store.py
#
# Purpose:
# Stage 6 ChromaDB collection setup for the school course catalog RAG demo.
#
# This file creates a local ChromaDB database and a course_catalog collection.
# It loads prepared course chunks from Stage 5 and stores them in ChromaDB
# with document text, stable IDs, and metadata tags.
#
# Design choices:
# - ChromaDB is used as the local vector database.
# - The collection is named course_catalog.
# - Cosine similarity is configured through Chroma's HNSW metadata.
# - Each course chunk is stored as one document in the collection.
#
# This stage does not run similarity search yet.
# Similarity search will be handled in the next stage.
#
# Run from the project root:
# python src/chroma_similarity_search/vector_store.py


import json
from typing import Any, Dict, List

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

from config import (
    CHROMA_COLLECTION_NAME,
    CHROMA_COLLECTION_REPORT_FILE,
    CHROMA_DB_DIR,
    COURSE_CATALOG_CHUNKS_FILE,
)


def load_course_chunks() -> List[Dict[str, Any]]:
    """Load prepared course chunks created during Stage 5."""
    if not COURSE_CATALOG_CHUNKS_FILE.exists():
        raise FileNotFoundError(
            f"Course chunks file not found: {COURSE_CATALOG_CHUNKS_FILE}"
        )

    return json.loads(COURSE_CATALOG_CHUNKS_FILE.read_text(encoding="utf-8"))


def validate_chunks(chunks: List[Dict[str, Any]]) -> None:
    """Validate that each chunk has the fields required for ChromaDB."""
    if not chunks:
        raise ValueError("No course chunks were loaded.")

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


def get_chroma_client() -> chromadb.PersistentClient:
    """Create a persistent local ChromaDB client."""
    CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)

    return chromadb.PersistentClient(path=str(CHROMA_DB_DIR))


def get_embedding_function() -> DefaultEmbeddingFunction:
    """
    Return the embedding function used by ChromaDB.

    The default Chroma embedding function keeps this demo simple and local.
    """
    return DefaultEmbeddingFunction()


def reset_collection(client: chromadb.PersistentClient) -> None:
    """Delete the existing collection if it already exists."""
    try:
        client.delete_collection(name=CHROMA_COLLECTION_NAME)
        print(f"Deleted existing collection: {CHROMA_COLLECTION_NAME}")
    except Exception:
        print(f"No existing collection to delete: {CHROMA_COLLECTION_NAME}")


def create_course_collection(client: chromadb.PersistentClient):
    """
    Create the ChromaDB course catalog collection.

    The hnsw:space metadata sets the similarity space to cosine.
    ChromaDB uses HNSW indexing internally for approximate nearest neighbor search.
    """
    embedding_function = get_embedding_function()

    collection = client.get_or_create_collection(
        name=CHROMA_COLLECTION_NAME,
        embedding_function=embedding_function,
        metadata={
            "hnsw:space": "cosine",
            "description": "Synthetic school course catalog collection for similarity search and RAG demo.",
        },
    )

    return collection


def add_chunks_to_collection(collection, chunks: List[Dict[str, Any]]) -> None:
    """Add prepared course chunks to the ChromaDB collection."""
    ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["document"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
    )


def build_collection_report(collection, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Build a simple report describing the ChromaDB collection setup."""
    return {
        "stage": "006_chromadb_collection_setup",
        "collection_name": CHROMA_COLLECTION_NAME,
        "chroma_db_dir": str(CHROMA_DB_DIR),
        "source_chunks_file": str(COURSE_CATALOG_CHUNKS_FILE),
        "document_count": collection.count(),
        "chunk_count_loaded": len(chunks),
        "similarity_space": "cosine",
        "index_type": "hnsw",
        "metadata_fields": [
            "course_id",
            "course_title",
            "department",
            "grade_level",
            "source_type",
            "record_type",
            "similarity_space",
        ],
    }


def save_collection_report(report: Dict[str, Any]) -> None:
    """Save the ChromaDB collection setup report as JSON."""
    CHROMA_COLLECTION_REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    CHROMA_COLLECTION_REPORT_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )


def print_collection_summary(report: Dict[str, Any]) -> None:
    """Print a readable terminal summary for Stage 6."""
    print("\nStage 6 - ChromaDB Collection Setup")
    print("=" * 45)
    print(f"Collection name: {report['collection_name']}")
    print(f"ChromaDB directory: {report['chroma_db_dir']}")
    print(f"Source chunks file: {report['source_chunks_file']}")
    print(f"Documents stored: {report['document_count']}")
    print(f"Similarity space: {report['similarity_space']}")
    print(f"Index type: {report['index_type']}")

    print("\nMetadata Fields")
    print("-" * 20)

    for field in report["metadata_fields"]:
        print(f"- {field}")

    print(f"\nCollection report saved to: {CHROMA_COLLECTION_REPORT_FILE}")


def main() -> None:
    """Run the Stage 6 ChromaDB collection setup."""
    chunks = load_course_chunks()
    validate_chunks(chunks)

    client = get_chroma_client()

    # Reset the collection so repeated runs stay predictable during development.
    reset_collection(client)

    collection = create_course_collection(client)
    add_chunks_to_collection(collection, chunks)

    report = build_collection_report(collection, chunks)
    save_collection_report(report)
    print_collection_summary(report)


if __name__ == "__main__":
    main()