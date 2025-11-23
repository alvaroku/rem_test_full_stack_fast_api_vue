from sqlmodel import Session, select
from .models import VerificationRequest, Status
from .rules import compute_risk_score, risk_level_from_score


def create_request(session: Session, payload: dict) -> VerificationRequest:
    score = compute_risk_score(payload)
    level = risk_level_from_score(score)
    req = VerificationRequest(
        full_name=payload.get("full_name"),
        email=payload.get("email"),
        phone=payload.get("phone"),
        country=payload.get("country"),
        document_type=payload.get("document_type"),
        document_number=payload.get("document_number"),
        document_url=payload.get("document_url"),
        risk_score=score,
        risk_level=level,
    )
    session.add(req)
    session.commit()
    session.refresh(req)
    return req


def list_requests(session: Session, name: str = None, status: Status = None):
    q = select(VerificationRequest)
    if name:
        q = q.where(VerificationRequest.full_name.ilike(f"%{name}%"))
    if status:
        q = q.where(VerificationRequest.status == status)
    results = session.exec(q).all()
    return results


def get_request(session: Session, request_id: int) -> VerificationRequest | None:
    return session.get(VerificationRequest, request_id)


def update_status(session: Session, request_id: int, new_status: Status):
    req = session.get(VerificationRequest, request_id)
    if not req:
        return None
    req.status = new_status
    session.add(req)
    session.commit()
    session.refresh(req)
    return req
