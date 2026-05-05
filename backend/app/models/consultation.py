"""Consultation models."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class ConsultationBase(BaseModel):
    user_id: int
    doctor_id: int
    scheduled_at: datetime
    notes: Optional[str] = None

class ConsultationCreate(ConsultationBase):
    pass

class ConsultationOut(ConsultationBase):
    id: int
    created_at: datetime
    updated_at: datetime
