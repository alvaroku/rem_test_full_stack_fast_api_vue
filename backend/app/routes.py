from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from sqlmodel import Session
from pydantic import BaseModel
from .db import get_session
from . import crud
from .models import VerificationRequest, VerificationRequestCreate, Status

class StatusUpdate(BaseModel):
    status: Status

router = APIRouter()


@router.post("/requests", response_model=VerificationRequest)
def create_request(payload: VerificationRequestCreate, session: Session = Depends(get_session)):
    data = payload.model_dump(exclude_unset=True)
    req = crud.create_request(session, data)
    return req


@router.get("/requests", response_model=List[VerificationRequest])
def list_requests(name: Optional[str] = Query(None), status: Optional[Status] = Query(None), session: Session = Depends(get_session)):
    results = crud.list_requests(session, name=name, status=status)
    return results


@router.get("/requests/{request_id}", response_model=VerificationRequest)
def get_request(request_id: int, session: Session = Depends(get_session)):
    req = crud.get_request(session, request_id)
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
    return req

@router.patch("/requests/{request_id}/status", response_model=VerificationRequest)
def patch_status(request_id: int, status_update: StatusUpdate, session: Session = Depends(get_session)):
    req = crud.update_status(session, request_id, status_update.status)
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
    return req
