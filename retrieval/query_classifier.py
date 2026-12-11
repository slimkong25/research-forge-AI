
import re

from retrieval.schemas import QueryClassification


ACADEMIC_TERMS = {
    "biology", "animal", "animals", "behaviour", "behavior",
    "psychology", "medicine", "medical", "health", "disease",
    "climate", "physics", "chemistry", "engineering",
    "artificial intelligence", "machine learning", "computer science",
    "education", "economics", "sociology", "environment",
    "hallucination", "retrieval augmented generation", "rag",
    "neural network", "genetics", "evolution", "ecology",
    "nutrition", "neuroscience", "technology"
}

ACADEMIC_INTENT = {
    "research", "study", "studies", "scientific",
    "evidence", "experiment", "literature review",
    "academic", "research paper", "causes", "effects",
    "impact", "mechanism", "how does", "why do",
    "why does", "how can", "what causes"
}

GENERAL_PATTERNS = [
    r"\bweather\b",
    r"\btime in\b",
    r"\bbest pizza topping\b",
    r"\bwhat should i eat\b",
    r"\btell me a joke\b",
    r"\bwrite me a poem\b",
    r"\bwho won\b",
]


def classify_query(query: str) -> QueryClassification:
    cleaned = query.strip().lower()

    if not cleaned:
        return QueryClassification(
            category="unsupported",
            reason="The research question is empty.",
            research_query=""
        )

    if any(re.search(pattern, cleaned) for pattern in GENERAL_PATTERNS):
        return QueryClassification(
            category="general",
            reason="This appears to be a general information request.",
            research_query=query.strip()
        )

    has_academic_term = any(
        term in cleaned for term in ACADEMIC_TERMS
    )

    has_academic_intent = any(
        phrase in cleaned for phrase in ACADEMIC_INTENT
    )

    if has_academic_term or has_academic_intent:
        return QueryClassification(
            category="academic",
            reason="The question appears suitable for scholarly research.",
            research_query=query.strip()
        )

    return QueryClassification(
        category="general",
        reason="This appears to be a general question rather than a clearly academic research request.",
        research_query=query.strip()
    )
