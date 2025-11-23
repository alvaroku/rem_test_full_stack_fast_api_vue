from .config import RISKY_EMAIL_DOMAINS, RESTRICTED_COUNTRIES, MIN_DOCUMENT_NUMBER_LENGTH


def compute_risk_score(data: dict) -> int:
    score = 0
    email = data.get("email", "")
    country = data.get("country", "")
    document_number = data.get("document_number", "")

    try:
        domain = email.split("@")[-1].lower()
    except Exception:
        domain = ""

    # domain penalty
    if domain in RISKY_EMAIL_DOMAINS:
        score += 40

    # restricted country
    if country in RESTRICTED_COUNTRIES:
        score += 30

    # document length
    if document_number and len(document_number) < MIN_DOCUMENT_NUMBER_LENGTH:
        score += 30

    if score > 100:
        score = 100
    return score


def risk_level_from_score(score: int) -> str:
    if score >= 60:
        return "alto"
    if score >= 30:
        return "medio"
    return "bajo"
