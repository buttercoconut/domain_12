"""Health Plan Service and generator."""
from datetime import datetime, timedelta
from typing import List
from .models.health_plan import HealthPlanCreate, HealthPlanOut
from .models.user import UserHealthPlanCreate, UserHealthPlanOut

# In-memory store
_health_plan_db: List[HealthPlanOut] = []
_user_health_plan_db: List[UserHealthPlanOut] = []
_next_id = 1
_next_user_plan_id = 1

class HealthPlanService:
    @staticmethod
    def create(plan: HealthPlanCreate) -> HealthPlanOut:
        global _next_id
        now = datetime.utcnow()
        hp = HealthPlanOut(
            id=_next_id,
            goal=plan.goal,
            target_date=plan.target_date,
            steps=plan.steps,
            created_at=now,
            updated_at=now,
        )
        _health_plan_db.append(hp)
        _next_id += 1
        return hp

    @staticmethod
    def list_all() -> List[HealthPlanOut]:
        return list(_health_plan_db)

    @staticmethod
    def get_by_id(plan_id: int) -> HealthPlanOut | None:
        for hp in _health_plan_db:
            if hp.id == plan_id:
                return hp
        return None

    @staticmethod
    def delete(plan_id: int) -> bool:
        global _health_plan_db
        before = len(_health_plan_db)
        _health_plan_db = [p for p in _health_plan_db if p.id != plan_id]
        return len(_health_plan_db) < before

class HealthPlanGenerator:
    """Generate a personalized plan based on user health records."""

    @staticmethod
    def generate(user_id: int, records: List[dict]) -> UserHealthPlanOut:
        # Very naive example: if weight > 80kg, suggest weight loss plan
        weight_records = [r for r in records if r.get("record_type") == "weight"]
        if not weight_records:
            goal = "Maintain current weight"
        else:
            latest = max(weight_records, key=lambda r: r["recorded_at"])
            if latest["value"] > 80:
                goal = "Reduce weight to 80kg"
            else:
                goal = "Maintain healthy weight"
        steps = ["Track daily calories", "Exercise 3 times a week", "Check weight weekly"]
        target_date = datetime.utcnow() + timedelta(days=90)
        now = datetime.utcnow()
        plan = UserHealthPlanOut(
            id=_next_user_plan_id,
            user_id=user_id,
            goal=goal,
            target_date=target_date,
            steps=steps,
            created_at=now,
            updated_at=now,
        )
        _user_health_plan_db.append(plan)
        _next_user_plan_id += 1
        return plan

    @staticmethod
    def list_for_user(user_id: int) -> List[UserHealthPlanOut]:
        return [p for p in _user_health_plan_db if p.user_id == user_id]
