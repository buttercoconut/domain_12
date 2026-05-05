"""Health Info Service."""
from typing import List
from datetime import datetime
from .models.health_info import HealthInfoCreate, HealthInfoOut

# In-memory store for demo purposes
_health_info_db: List[HealthInfoOut] = []
_next_id = 1

class HealthInfoService:
    @staticmethod
    def create(info: HealthInfoCreate) -> HealthInfoOut:
        global _next_id
        now = datetime.utcnow()
        health_info = HealthInfoOut(
            id=_next_id,
            title=info.title,
            summary=info.summary,
            content=info.content,
            category=info.category,
            tags=info.tags,
            source=info.source,
            published_at=info.published_at,
            created_at=now,
            updated_at=now,
        )
        _health_info_db.append(health_info)
        _next_id += 1
        return health_info

    @staticmethod
    def list_all() -> List[HealthInfoOut]:
        return list(_health_info_db)

    @staticmethod
    def get_by_id(info_id: int) -> HealthInfoOut | None:
        for info in _health_info_db:
            if info.id == info_id:
                return info
        return None

    @staticmethod
    def delete(info_id: int) -> bool:
        global _health_info_db
        before = len(_health_info_db)
        _health_info_db = [i for i in _health_info_db if i.id != info_id]
        return len(_health_info_db) < before
