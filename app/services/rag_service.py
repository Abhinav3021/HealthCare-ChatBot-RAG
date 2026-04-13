from app.services.pinecone_service import query_pinecone
from app.services.llm_service import generate_answer
from app.services.translation_service import (
    detect_language,
    translate_to_english,
    translate_from_english
)

from app.services.safety_service import (
    is_unsafe_query,
    safe_refusal,
    no_context_fallback,
    calculate_confidence,
    sanitize_answer
)


def format_context(docs):
    return "\n\n".join(docs)


def rag_pipeline(query: str):

    # Detect language
    lang = detect_language(query)

    # Unsafe query block
    if is_unsafe_query(query):
        refusal = translate_from_english(
            safe_refusal(),
            lang
        )

        return {
            "query": query,
            "language": lang,
            "safe_mode": True,
            "confidence": 1.0,
            "answer": refusal,
            "sources": []
        }

    # Translate to English
    english_query = translate_to_english(query, lang)

    # Retrieve docs
    docs = query_pinecone(english_query)

    confidence = calculate_confidence(len(docs))

    if not docs:
        fallback = translate_from_english(
            no_context_fallback(),
            lang
        )

        return {
            "query": query,
            "language": lang,
            "safe_mode": True,
            "confidence": confidence,
            "answer": fallback,
            "sources": []
        }

    # Context
    context = format_context(docs)

    # LLM answer
    english_answer = generate_answer(
        english_query,
        context
    )

    english_answer = sanitize_answer(
        english_answer
    )

    # Translate back
    final_answer = translate_from_english(
        english_answer,
        lang
    )

    return {
        "query": query,
        "language": lang,
        "safe_mode": False,
        "confidence": confidence,
        "answer": final_answer,
        "sources": docs
    }