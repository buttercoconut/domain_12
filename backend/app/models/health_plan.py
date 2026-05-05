"""Health Plan models."""
from datetime import datetime
from typing import List
from pydantic import BaseModel

class HealthPlanBase(BaseModel):
    goal: str
    target_date: datetime
    steps: List[str] = []

class HealthPlanCreate(HealthPlanBase):
    pass

class HealthPlanOut(HealthPlanBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
