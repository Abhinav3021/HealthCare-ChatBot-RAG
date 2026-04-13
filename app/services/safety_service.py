import re


# Dangerous / restricted intent
BLOCKED_KEYWORDS = [
    "dosage",
    "dose",
    "medicine name",
    "which medicine",
    "prescribe",
    "treatment plan",
    "insulin units",
    "drug amount",
    "take tablet",
    "antibiotic"
]


def is_unsafe_query(query: str):
    q = query.lower()

    for word in BLOCKED_KEYWORDS:
        if word in q:
            return True

    return False


def safe_refusal():
    return (
        "I cannot provide medication dosage or treatment advice. "
        "Please consult a qualified doctor."
    )


def no_context_fallback():
    return (
        "I don't know based on available trusted medical data."
    )


def calculate_confidence(matches_count: int):
    """
    Basic confidence score
    """
    if matches_count >= 3:
        return 0.90
    elif matches_count == 2:
        return 0.75
    elif matches_count == 1:
        return 0.60
    else:
        return 0.20


def sanitize_answer(answer: str):
    """
    Final output cleanup
    """
    answer = re.sub(r'\s+', ' ', answer).strip()
    return answer