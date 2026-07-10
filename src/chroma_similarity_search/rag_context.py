# src/chroma_similarity_search/rag_context.py
#
# Purpose:
# Handle RAG context formatting, filtering, and reranking.
#
# Responsibilities:
# - format retrieved course matches
# - extract fields from retrieved context
# - tokenize query terms
# - detect direct query intent signals
# - filter weak broad-word matches from final RAG context
# - rerank selected matches
#
# Design choices:
# - Separates context management from response generation.
# - Handles the critical filtering logic that removes false positives.
# - Keeps the logic for detecting whether a query matches a retrieved course.


import re
from typing import Any, Dict, List, Tuple


# Words that are too broad to prove a course is relevant by themselves.
# Example: "science" alone should not cause Computer Science to appear
# for a biology/environment query.
BROAD_QUERY_TERMS = {
    "a",
    "an",
    "and",
    "are",
    "class",
    "course",
    "courses",
    "for",
    "help",
    "i",
    "in",
    "interest",
    "interested",
    "learn",
    "like",
    "me",
    "my",
    "need",
    "science",
    "student",
    "study",
    "take",
    "the",
    "to",
    "want",
    "with",
}


def format_course_match(result: Dict[str, Any]) -> Dict[str, Any]:
    """
    Format one retrieved course match for the RAG response.

    This keeps only the information needed for a clear recommendation.
    """
    metadata = result.get("metadata", {})

    return {
        "rank": result.get("rank"),
        "course_id": metadata.get("course_id"),
        "course_title": metadata.get("course_title"),
        "department": metadata.get("department"),
        "grade_level": metadata.get("grade_level"),
        "similarity_score": result.get("similarity_score"),
        "match_quality": result.get("match_quality"),
        "supporting_context": result.get("document"),
    }


def extract_field_from_context(context: str, field_name: str) -> str:
    """
    Extract a simple field from the retrieved course document text.

    Example:
    field_name = "Description"
    returns the description line from the course document.
    """
    if not context:
        return ""

    prefix = f"{field_name}:"

    for line in context.splitlines():
        if line.startswith(prefix):
            return line.replace(prefix, "", 1).strip()

    return ""


def get_query_tokens(query: str) -> List[str]:
    """
    Extract meaningful query tokens for simple intent checking.

    Broad words are removed so that a word like "science" does not over-match
    unrelated courses such as Computer Science when the query intent is biology
    or environmental science.
    """
    tokens = re.findall(r"[a-zA-Z]+", query.lower())

    return [
        token
        for token in tokens
        if token not in BROAD_QUERY_TERMS and len(token) > 2
    ]


def has_direct_intent_signal(query: str, match: Dict[str, Any]) -> bool:
    """
    Check whether a retrieved match directly reflects a meaningful part of the query.

    This helps keep relevant weak-score matches such as English Composition for:
    "I like English and Biology"

    It also helps remove broad false positives such as Computer Science for:
    "I like biology and environmental science"
    """
    query_tokens = get_query_tokens(query)

    if not query_tokens:
        return False

    searchable_text = " ".join(
        [
            str(match.get("course_id", "")),
            str(match.get("course_title", "")),
            str(match.get("department", "")),
            str(match.get("supporting_context", "")),
        ]
    ).lower()

    return any(token in searchable_text for token in query_tokens)


def rerank_matches(matches: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Re-rank selected matches so the final RAG answer has clean numbering.

    The original retrieval rank is preserved as original_rank.
    """
    reranked_matches = []

    for index, match in enumerate(matches, start=1):
        updated_match = dict(match)
        updated_match["original_rank"] = match.get("rank")
        updated_match["rank"] = index
        reranked_matches.append(updated_match)

    return reranked_matches


def filter_matches_for_rag_response(
    query: str,
    matches: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    Filter retrieved matches before building the final RAG response.

    Similarity search can return weak matches because a query shares a broad word
    with a course title. For example, "environmental science" may retrieve
    Computer Science because both include "science".

    This function keeps:
    - strong matches
    - moderate matches
    - weak matches that have a direct intent signal from the query

    It filters:
    - weak matches with no meaningful query overlap

    The final RAG answer stays focused, while the raw retrieval can still be
    inspected through the saved report.
    """
    if not matches:
        return [], []

    selected_matches = []
    excluded_matches = []

    for match in matches:
        match_quality = match.get("match_quality")
        direct_signal = has_direct_intent_signal(query, match)

        if match_quality in {"strong", "moderate"} or direct_signal:
            selected_matches.append(match)
        else:
            excluded_matches.append(match)

    if selected_matches:
        return rerank_matches(selected_matches), excluded_matches

    # Fallback: if every result was filtered, keep the top result so the user
    # still gets a response rather than an empty answer.
    return rerank_matches([matches[0]]), matches[1:]
