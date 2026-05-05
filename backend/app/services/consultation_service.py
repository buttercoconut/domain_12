"""Consultation Service."""
from datetime import datetime
from typing import List
from .models.consultation import ConsultationCreate, ConsultationOut

_consultation_db: List[ConsultationOut] = []
_next_id = 1

class ConsultationService:
    @staticmethod
    def schedule(consult: ConsultationCreate) -> ConsultationOut:
        global _next_id
        now = datetime.utcnow()
        c = ConsultationOut(
            id=_next_id,
            user_id=consult.user_id,
            doctor_id=consult.doctor_id,
            scheduled_at=consult.scheduled_at,
            notes=consult.notes,
            created_at=now,
            updated_at=now,
        )
        _consultation_db.append(c)
        _next_id += 1
        return c

    @staticmethod
    def list_all() -> List[ConsultationOut]:
        return list(_consultation_db)

    @staticmethod
    def get_by_id(cid: int) -> ConsultationOut | None:
        for c in _consultation_db:
            if c.id == cid:
                return c
        return None

    @staticmethod
    def cancel(cid: int) -> bool:
        global _consultation_db
        before = len(_consultation_db)
        _consultation_db = [c for c in _consultation_db if c.id != cid]
        return len(_consultation_db) < before
