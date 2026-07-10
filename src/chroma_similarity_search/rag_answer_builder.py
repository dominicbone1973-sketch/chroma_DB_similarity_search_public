# src/chroma_similarity_search/rag_answer_builder.py
#
# Purpose:
# Build simple template-based RAG answers from filtered course matches.
#
# Responsibilities:
# - build a single-course recommendation answer
# - build a multi-course recommendation answer
# - build the final simple template-based RAG answer
#
# Design choices:
# - Separates answer generation from context filtering.
# - Uses a simple template approach, no external LLM.
# - Extracts course details from the supporting context strings.


from typing import Any, Dict, List

from rag_context import extract_field_from_context


def build_single_course_answer(match: Dict[str, Any]) -> str:
    """
    Build an answer when one course is clearly the main recommendation.
    """
    description = extract_field_from_context(
        match["supporting_context"],
        "Description",
    )

    recommended_for = extract_field_from_context(
        match["supporting_context"],
        "Recommended For",
    )

    answer_lines = [
        f"Based on your question, the strongest course recommendation is "
        f"{match['course_title']} ({match['course_id']}).",
        "",
        f"This course is in the {match['department']} department and is listed for "
        f"grade level {match['grade_level']}.",
        "",
        "Why this course fits:",
        f"- {description}",
    ]

    if recommended_for:
        answer_lines.append(f"- Recommended for: {recommended_for}")

    return "\n".join(answer_lines)


def build_multi_course_answer(matches: List[Dict[str, Any]]) -> str:
    """
    Build an answer when the query reasonably matches multiple courses.

    In multi-interest queries, multiple courses are treated as main recommendations.
    """
    answer_lines = [
        "Your question points to more than one course area.",
        "",
        "Based on the retrieved course catalog context, the main matching courses are:",
    ]

    for match in matches:
        description = extract_field_from_context(
            match["supporting_context"],
            "Description",
        )

        recommended_for = extract_field_from_context(
            match["supporting_context"],
            "Recommended For",
        )

        answer_lines.extend(
            [
                "",
                f"{match['rank']}. {match['course_title']} ({match['course_id']})",
                f"   Department: {match['department']}",
                f"   Grade Level: {match['grade_level']}",
                f"   Similarity Score: {match['similarity_score']}",
                f"   Match Quality: {match['match_quality']}",
                f"   Why it fits: {description}",
            ]
        )

        if recommended_for:
            answer_lines.append(f"   Recommended for: {recommended_for}")

    answer_lines.extend(
        [
            "",
            "Recommendation summary:",
            "These courses should be reviewed together because the query matches multiple relevant course areas.",
            "The response keeps relevant retrieved courses in the main answer and filters weak broad-word matches when needed.",
        ]
    )

    return "\n".join(answer_lines)


def build_simple_answer(query: str, matches: List[Dict[str, Any]]) -> str:
    """
    Build a simple grounded recommendation answer from retrieved course matches.

    This function does not invent courses.
    It only uses courses returned by similarity search and selected for the RAG response.
    """
    if not matches:
        return (
            "I could not find a strong course recommendation for your question. "
            "Try asking with more detail about the subject, skill, or career interest."
        )

    if len(matches) == 1:
        return build_single_course_answer(matches[0])

    return build_multi_course_answer(matches)
