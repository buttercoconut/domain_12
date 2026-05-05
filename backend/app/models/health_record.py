"""Health Record models."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class HealthRecordBase(BaseModel):
    user_id: int
    record_type: str
    value: float
    unit: str
    recorded_at: datetime
    notes: Optional[str] = None

class HealthRecordCreate(HealthRecordBase):
    pass

class HealthRecordOut(HealthRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime
