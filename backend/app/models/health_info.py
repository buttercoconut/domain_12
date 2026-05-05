"""Health Information models."""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

class HealthInfoBase(BaseModel):
    title: str
    summary: str
    content: str
    category: str
    tags: List[str] = []
    source: Optional[str] = None
    published_at: Optional[datetime] = None

class HealthInfoCreate(HealthInfoBase):
    pass

class HealthInfoOut(HealthInfoBase):
    id: int
    created_at: datetime
    updated_at: datetime

class HealthInfoLike(BaseModel):
    user_id: int
    health_info_id: int
    liked_at: datetime

class HealthInfoSave(BaseModel):
    user_id: int
    health_info_id: int
    saved_at: datetime
