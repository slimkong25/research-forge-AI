
from retrieval.query_classifier import classify_query


def test_rag_question_is_academic():
    result = classify_query(
        "How does RAG reduce hallucinations in LLMs?"
    )
    assert result.category == "academic"


def test_animal_question_is_academic():
    result = classify_query(
        "Why do animals poop in open ground?"
    )
    assert result.category == "academic"


def test_pizza_question_is_general():
    result = classify_query(
        "What is the best pizza topping?"
    )
    assert result.category == "general"


def test_empty_question_is_unsupported():
    result = classify_query("")
    assert result.category == "unsupported"
