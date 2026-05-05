# api/health_plan.py
from fastapi import APIRouter, Depends
from ..services.health_plan_generator import HealthPlanGenerator
from ..models.user import User

router = APIRouter(prefix="/health-plan", tags=["Health Plan"])

@router.post("/generate")
async def generate_plan(user: User):
    generator = HealthPlanGenerator(user.dict())
    plan = generator.generate()
    return {"user_id": user.id, "plan": plan}
