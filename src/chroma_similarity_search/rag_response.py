# src/chroma_similarity_search/rag_response.py
#
# Purpose:
# Stage 8 simple RAG-style response orchestration for the school course catalog demo.
#
# This file orchestrates the RAG workflow:
# - runs similarity search
# - filters and reranks retrieved context
# - builds a simple recommendation-style answer
# - generates and saves a JSON report
# - prints output to the terminal
#
# Design choices:
# - This is a lightweight RAG demo.
# - No external LLM is used.
# - The response is generated from retrieved course context using a Python template.
# - This keeps the project simple, explainable, and portfolio-friendly.
# - Context filtering and answer building are split into separate modules.
#
# Important Stage 8 behavior:
# - Single-interest queries can return one main recommendation.
# - Multi-interest queries can return multiple main recommendations.
# - Weak broad-word matches can be filtered from the final RAG answer.
#
# RAG flow:
# User query -> similarity search -> format context -> filter context -> build answer -> report
#
# Run from the project root:
# python src/chroma_similarity_search/rag_response.py
#
# Example custom query:
# python src/chroma_similarity_search/rag_response.py "I like English and Biology" --top-k 5


import argparse
import json
from typing import Any, Dict, List

from config import RAG_RESPONSE_RESULTS_FILE
from rag_answer_builder import build_simple_answer
from rag_context import (
    filter_matches_for_rag_response,
    format_course_match,
)
from similarity_search import run_similarity_search


# Report generation and output functions.

def build_rag_response_report(
    query: str,
    top_k: int,
    min_similarity: float,
    raw_matches: List[Dict[str, Any]],
    rag_matches: List[Dict[str, Any]],
    excluded_matches: List[Dict[str, Any]],
    answer: str,
) -> Dict[str, Any]:
    """Build the Stage 8 RAG response output report."""
    answer_mode = (
        "single_course_recommendation"
        if len(rag_matches) == 1
        else "multi_course_recommendation"
    )

    return {
        "stage": "008_simple_rag_response",
        "query": query,
        "top_k": top_k,
        "min_similarity": min_similarity,
        "response_type": "template_based_rag_response",
        "answer_mode": answer_mode,
        "uses_external_llm": False,
        "raw_retrieved_context_count": len(raw_matches),
        "used_context_count": len(rag_matches),
        "excluded_context_count": len(excluded_matches),
        "answer": answer,
        "used_context": rag_matches,
        "excluded_context": excluded_matches,
        "raw_retrieved_context": raw_matches,
    }


def save_rag_response_report(report: Dict[str, Any]) -> None:
    """Save the simple RAG response output as JSON."""
    RAG_RESPONSE_RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    RAG_RESPONSE_RESULTS_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )


def print_rag_response(report: Dict[str, Any]) -> None:
    """Print the Stage 8 RAG response in the terminal."""
    print("\nStage 8 - Simple RAG Response")
    print("=" * 40)
    print(f"Query: {report['query']}")
    print(f"Raw retrieved context count: {report['raw_retrieved_context_count']}")
    print(f"Used context count: {report['used_context_count']}")
    print(f"Excluded context count: {report['excluded_context_count']}")
    print(f"Answer mode: {report['answer_mode']}")
    print(f"Uses external LLM: {report['uses_external_llm']}")

    print("\nGenerated Response")
    print("-" * 25)
    print(report["answer"])

    if report["excluded_context"]:
        print("\nExcluded Weak Matches")
        print("-" * 25)

        for match in report["excluded_context"]:
            print(
                f"- {match.get('course_title')} "
                f"({match.get('course_id')}), "
                f"score: {match.get('similarity_score')}, "
                f"quality: {match.get('match_quality')}"
            )

    print(f"\nRAG response report saved to: {RAG_RESPONSE_RESULTS_FILE}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the simple RAG response demo."""
    parser = argparse.ArgumentParser(
        description="Generate a simple RAG-style course recommendation response."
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
        help="Maximum number of retrieved courses to use as context.",
    )

    parser.add_argument(
        "--min-similarity",
        type=float,
        default=0.30,
        help="Minimum similarity score required to retrieve a result.",
    )

    return parser.parse_args()


def main() -> None:
    """Run the Stage 8 simple RAG response workflow."""
    args = parse_args()

    search_results = run_similarity_search(
        query=args.query,
        top_k=args.top_k,
        min_similarity=args.min_similarity,
    )

    raw_matches = [format_course_match(result) for result in search_results]

    rag_matches, excluded_matches = filter_matches_for_rag_response(
        query=args.query,
        matches=raw_matches,
    )

    answer = build_simple_answer(
        query=args.query,
        matches=rag_matches,
    )

    report = build_rag_response_report(
        query=args.query,
        top_k=args.top_k,
        min_similarity=args.min_similarity,
        raw_matches=raw_matches,
        rag_matches=rag_matches,
        excluded_matches=excluded_matches,
        answer=answer,
    )

    save_rag_response_report(report)
    print_rag_response(report)


if __name__ == "__main__":
    main()