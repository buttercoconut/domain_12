# api/__init__.py
from .health_plan import router as health_plan_router

__all__ = ["health_plan_router"]
