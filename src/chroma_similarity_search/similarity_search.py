# src/chroma_similarity_search/similarity_search.py
#
# Purpose:
# Stage 7 embeddings and HNSW similarity search for the school course catalog RAG demo.
#
# This file connects to the existing ChromaDB course_catalog collection,
# accepts natural-language student questions, and returns the most relevant courses.
#
# Design choices:
# - ChromaDB stores the course documents and embeddings.
# - The course_catalog collection was configured with cosine similarity.
# - ChromaDB uses HNSW indexing internally for vector search.
# - Metadata is returned with each result to make matches explainable.
# - Weak matches are filtered out using a minimum similarity threshold.
#
# Important note:
# ChromaDB returns distances where lower values mean closer matches.
# This demo calculates a simple readable similarity score as:
# similarity_score = 1 - distance
#
# This score is useful for a portfolio demo, but it should not be treated as
# a production confidence score.
#
# Run from the project root:
# python src/chroma_similarity_search/similarity_search.py
#
# Example custom query:
# python src/chroma_similarity_search/similarity_search.py "I need help with essays, grammar, and citations."


import argparse
import json
from typing import Any, Dict, List

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

from config import (
    CHROMA_COLLECTION_NAME,
    CHROMA_DB_DIR,
    SIMILARITY_SEARCH_RESULTS_FILE,
)


def get_chroma_collection():
    """
    Connect to the existing local ChromaDB collection.

    The collection should already exist from Stage 6.
    """
    client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
    embedding_function = DefaultEmbeddingFunction()

    return client.get_collection(
        name=CHROMA_COLLECTION_NAME,
        embedding_function=embedding_function,
    )


def get_match_quality(similarity_score: float) -> str:
    """
    Convert a similarity score into a simple readable match label.

    These labels are for demo interpretation only.
    """
    if similarity_score >= 0.55:
        return "strong"

    if similarity_score >= 0.40:
        return "moderate"

    return "weak"


def run_similarity_search(
    query: str,
    top_k: int = 3,
    min_similarity: float = 0.30,
) -> List[Dict[str, Any]]:
    """
    Run a similarity search against the ChromaDB course catalog collection.

    The function retrieves more candidates than needed, then filters out weak matches.
    This prevents unrelated courses from being displayed just because top_k asked for more results.
    """
    collection = get_chroma_collection()

    document_count = collection.count()

    if document_count == 0:
        raise ValueError("The ChromaDB collection is empty. Run vector_store.py first.")

    candidate_count = min(max(top_k * 3, top_k), document_count)

    results = collection.query(
        query_texts=[query],
        n_results=candidate_count,
        include=["documents", "metadatas", "distances"],
    )

    ids = results.get("ids", [[]])[0]
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    filtered_results = []

    for index, document_id in enumerate(ids):
        distance = distances[index]
        similarity_score = 1 - distance

        if similarity_score < min_similarity:
            continue

        result = {
            "rank": len(filtered_results) + 1,
            "id": document_id,
            "distance": round(distance, 4),
            "similarity_score": round(similarity_score, 4),
            "match_quality": get_match_quality(similarity_score),
            "metadata": metadatas[index],
            "document": documents[index],
        }

        filtered_results.append(result)

        if len(filtered_results) == top_k:
            break

    return filtered_results


def build_search_report(
    query: str,
    top_k: int,
    min_similarity: float,
    results: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Build a JSON report for the similarity search run."""
    return {
        "stage": "007_embeddings_and_hnsw_similarity_search",
        "collection_name": CHROMA_COLLECTION_NAME,
        "chroma_db_dir": str(CHROMA_DB_DIR),
        "query": query,
        "top_k": top_k,
        "min_similarity": min_similarity,
        "similarity_space": "cosine",
        "index_type": "hnsw",
        "result_count": len(results),
        "results": results,
    }


def save_search_report(report: Dict[str, Any]) -> None:
    """Save the latest similarity search results as JSON."""
    SIMILARITY_SEARCH_RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    SIMILARITY_SEARCH_RESULTS_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )


def print_search_results(report: Dict[str, Any]) -> None:
    """Print readable similarity search results in the terminal."""
    print("\nStage 7 - Embeddings and HNSW Similarity Search")
    print("=" * 55)
    print(f"Collection: {report['collection_name']}")
    print(f"Similarity space: {report['similarity_space']}")
    print(f"Index type: {report['index_type']}")
    print(f"Query: {report['query']}")
    print(f"Top K: {report['top_k']}")
    print(f"Minimum similarity: {report['min_similarity']}")

    print("\nSearch Results")
    print("-" * 25)

    if not report["results"]:
        print("No results met the minimum similarity threshold.")
        print("Try lowering --min-similarity or using a broader query.")
        return

    for result in report["results"]:
        metadata = result["metadata"]

        print(f"\nRank {result['rank']}")
        print(f"Course: {metadata.get('course_title')}")
        print(f"Course ID: {metadata.get('course_id')}")
        print(f"Department: {metadata.get('department')}")
        print(f"Grade Level: {metadata.get('grade_level')}")
        print(f"Distance: {result['distance']}")
        print(f"Similarity Score: {result['similarity_score']}")
        print(f"Match Quality: {result['match_quality']}")

        print("\nDocument Preview:")
        print(result["document"][:500])

    print(f"\nSearch report saved to: {SIMILARITY_SEARCH_RESULTS_FILE}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the similarity search demo."""
    parser = argparse.ArgumentParser(
        description="Run ChromaDB similarity search against the school course catalog."
    )

    parser.add_argument(
        "query",
        nargs="?",
        default="I want to learn coding and build software applications.",
        help="Natural-language student query.",
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=3,
        help="Maximum number of matching courses to return.",
    )

    parser.add_argument(
        "--min-similarity",
        type=float,
        default=0.30,
        help="Minimum similarity score required to show a result.",
    )

    return parser.parse_args()


def main() -> None:
    """Run the Stage 7 similarity search workflow."""
    args = parse_args()

    results = run_similarity_search(
        query=args.query,
        top_k=args.top_k,
        min_similarity=args.min_similarity,
    )

    report = build_search_report(
        query=args.query,
        top_k=args.top_k,
        min_similarity=args.min_similarity,
        results=results,
    )

    save_search_report(report)
    print_search_results(report)


if __name__ == "__main__":
    main()