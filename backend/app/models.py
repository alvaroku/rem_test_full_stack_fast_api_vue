from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime
from enum import Enum

class Status(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    requires_information = "requires_information"

class VerificationRequestCreate(SQLModel):
    full_name: str
    email: str
    phone: str
    country: str
    document_type: str
    document_number: str
    document_url: Optional[str] = None

class VerificationRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    email: str
    phone: str
    country: str
    document_type: str
    document_number: str
    document_url: Optional[str] = None
    status: Status = Field(default=Status.pending)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    risk_score: Optional[int] = None
    risk_level: Optional[str] = None
