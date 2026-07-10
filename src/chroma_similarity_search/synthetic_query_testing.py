# src/chroma_similarity_search/synthetic_query_testing.py
#
# Purpose:
# Stage 9 synthetic query testing for the school course catalog RAG demo.
#
# This file runs realistic student-style queries against the current
# similarity search and simple RAG response pipeline.
#
# It tests the core RAG workflow:
# - similarity search retrieval
# - context filtering and reranking
# - answer building
#
# Run from the project root:
# python src/chroma_similarity_search/synthetic_query_testing.py


import json
from typing import Any, Dict, List

from config import SYNTHETIC_QUERY_TEST_RESULTS_FILE
from rag_answer_builder import build_simple_answer
from rag_context import (
    filter_matches_for_rag_response,
    format_course_match,
)
from similarity_search import run_similarity_search


def get_synthetic_test_cases() -> List[Dict[str, Any]]:
    """
    Return synthetic student queries with expected course IDs.

    expected_course_ids:
    Courses that should appear in the final used RAG context.

    expected_not_used_course_ids:
    Courses that may appear in raw retrieval, but should not be used in
    the final answer for that query.
    """
    return [
        {
            "test_id": "focused_english",
            "query": "I need help with essays, grammar, and citations.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["ENG-101"],
            "expected_not_used_course_ids": [],
            "notes": "Focused English writing query should return English Composition.",
        },
        {
            "test_id": "mixed_english_biology",
            "query": "I like English and Biology.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["ENG-101", "SCI-101"],
            "expected_not_used_course_ids": [],
            "notes": "Mixed-interest query should keep both English and Biology as main recommendations.",
        },
        {
            "test_id": "biology_environment_no_computer_science",
            "query": "I like biology and environmental science.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["SCI-101", "SCI-205"],
            "expected_not_used_course_ids": ["CS-101"],
            "notes": "Biology/environment query should not use Computer Science just because of the word science.",
        },
        {
            "test_id": "focused_computer_science",
            "query": "I want to learn coding, debugging, algorithms, and apps.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["CS-101"],
            "expected_not_used_course_ids": [],
            "notes": "Coding query should return Computer Science Basics.",
        },
        {
            "test_id": "focused_environmental_science",
            "query": "I want to learn about ecosystems, climate, conservation, and pollution.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["SCI-205"],
            "expected_not_used_course_ids": [],
            "notes": "Environment query should return Environmental Science.",
        },
        {
            "test_id": "focused_statistics",
            "query": "I want to learn about statistics, charts, data, and probability.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["MATH-205"],
            "expected_not_used_course_ids": [],
            "notes": "Data and probability query should return Statistics and Data Literacy.",
        },
        {
            "test_id": "focused_business",
            "query": "I am interested in business, money, entrepreneurship, and starting a company.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["BUS-101"],
            "expected_not_used_course_ids": [],
            "notes": "Business query should return Business Studies.",
        },
        {
            "test_id": "focused_health",
            "query": "I want to learn about nutrition, exercise, wellness, and health careers.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["HEALTH-101"],
            "expected_not_used_course_ids": [],
            "notes": "Health and wellness query should return Health Science.",
        },
        {
            "test_id": "focused_art",
            "query": "I like drawing, design, creativity, and visual projects.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["ART-101"],
            "expected_not_used_course_ids": [],
            "notes": "Creative visual query should return Art and Design.",
        },
        {
            "test_id": "focused_history",
            "query": "I want to learn about civilizations, revolutions, culture, and global events.",
            "top_k": 5,
            "min_similarity": 0.30,
            "expected_course_ids": ["HIST-101"],
            "expected_not_used_course_ids": [],
            "notes": "History query should return World History.",
        },
    ]


def get_course_ids(matches: List[Dict[str, Any]]) -> List[str]:
    """Return course IDs from a list of formatted course matches."""
    return [
        match.get("course_id")
        for match in matches
        if match.get("course_id")
    ]


def check_expected_courses(
    used_course_ids: List[str],
    expected_course_ids: List[str],
) -> bool:
    """Check whether all expected course IDs were used in the final RAG context."""
    return all(
        expected_course_id in used_course_ids
        for expected_course_id in expected_course_ids
    )


def check_excluded_courses(
    used_course_ids: List[str],
    expected_not_used_course_ids: List[str],
) -> bool:
    """Check whether unwanted course IDs were excluded from the final RAG context."""
    return all(
        excluded_course_id not in used_course_ids
        for excluded_course_id in expected_not_used_course_ids
    )


def run_single_test(test_case: Dict[str, Any]) -> Dict[str, Any]:
    """
    Run one synthetic query test.

    This uses the same retrieval and RAG filtering flow as the current
    pre-refactor RAG response pipeline.
    """
    query = test_case["query"]
    top_k = test_case["top_k"]
    min_similarity = test_case["min_similarity"]

    search_results = run_similarity_search(
        query=query,
        top_k=top_k,
        min_similarity=min_similarity,
    )

    raw_matches = [
        format_course_match(result)
        for result in search_results
    ]

    used_matches, excluded_matches = filter_matches_for_rag_response(
        query=query,
        matches=raw_matches,
    )

    answer = build_simple_answer(
        query=query,
        matches=used_matches,
    )

    raw_course_ids = get_course_ids(raw_matches)
    used_course_ids = get_course_ids(used_matches)
    excluded_course_ids = get_course_ids(excluded_matches)

    expected_course_ids = test_case["expected_course_ids"]
    expected_not_used_course_ids = test_case["expected_not_used_course_ids"]

    expected_courses_found = check_expected_courses(
        used_course_ids=used_course_ids,
        expected_course_ids=expected_course_ids,
    )

    excluded_courses_not_used = check_excluded_courses(
        used_course_ids=used_course_ids,
        expected_not_used_course_ids=expected_not_used_course_ids,
    )

    passed = expected_courses_found and excluded_courses_not_used

    return {
        "test_id": test_case["test_id"],
        "query": query,
        "top_k": top_k,
        "min_similarity": min_similarity,
        "passed": passed,
        "notes": test_case["notes"],
        "expected_course_ids": expected_course_ids,
        "expected_not_used_course_ids": expected_not_used_course_ids,
        "raw_course_ids": raw_course_ids,
        "used_course_ids": used_course_ids,
        "excluded_course_ids": excluded_course_ids,
        "raw_retrieved_context_count": len(raw_matches),
        "used_context_count": len(used_matches),
        "excluded_context_count": len(excluded_matches),
        "answer_preview": answer[:600],
    }


def build_test_report(test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Build the Stage 9 synthetic query testing report."""
    passed_count = sum(
        1
        for result in test_results
        if result["passed"]
    )

    failed_count = len(test_results) - passed_count

    return {
        "stage": "009_synthetic_query_testing",
        "test_phase": "baseline_before_refactor",
        "test_count": len(test_results),
        "passed_count": passed_count,
        "failed_count": failed_count,
        "all_tests_passed": failed_count == 0,
        "results": test_results,
    }


def save_test_report(report: Dict[str, Any]) -> None:
    """Save the synthetic query test report as JSON."""
    SYNTHETIC_QUERY_TEST_RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    SYNTHETIC_QUERY_TEST_RESULTS_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )


def print_test_report(report: Dict[str, Any]) -> None:
    """Print a readable Stage 9 synthetic query testing summary."""
    print("\nStage 9 - Synthetic Query Testing")
    print("=" * 40)
    print(f"Test phase: {report['test_phase']}")
    print(f"Tests run: {report['test_count']}")
    print(f"Passed: {report['passed_count']}")
    print(f"Failed: {report['failed_count']}")
    print(f"All tests passed: {report['all_tests_passed']}")

    print("\nResults")
    print("-" * 20)

    for result in report["results"]:
        status = "PASS" if result["passed"] else "FAIL"

        print(f"\n[{status}] {result['test_id']}")
        print(f"Query: {result['query']}")
        print(f"Expected used: {result['expected_course_ids']}")
        print(f"Actual used: {result['used_course_ids']}")

        if result["expected_not_used_course_ids"]:
            print(f"Expected not used: {result['expected_not_used_course_ids']}")
            print(f"Actual excluded: {result['excluded_course_ids']}")

    print(f"\nSynthetic query test report saved to: {SYNTHETIC_QUERY_TEST_RESULTS_FILE}")


def main() -> None:
    """Run all Stage 9 synthetic query tests."""
    test_cases = get_synthetic_test_cases()

    test_results = [
        run_single_test(test_case)
        for test_case in test_cases
    ]

    report = build_test_report(test_results)

    save_test_report(report)
    print_test_report(report)


if __name__ == "__main__":
    main()