# services/health_plan_generator.py
from typing import Dict, Any

class HealthPlanGenerator:
    """Generate personalized health plans based on user data."""

    def __init__(self, user_data: Dict[str, Any]):
        self.user_data = user_data

    def generate(self) -> Dict[str, Any]:
        # Simple rule‑based example – replace with real logic
        plan = {
            "goal": "Maintain healthy weight",
            "diet": "Balanced diet with 50% carbs, 30% protein, 20% fats",
            "exercise": "30 minutes moderate cardio 5 days a week",
            "checkups": "Annual physical exam",
        }
        # Adjust plan based on age and health metrics
        age = self.user_data.get("age", 0)
        if age > 50:
            plan["exercise"] = "20 minutes low‑impact cardio 5 days a week"
            plan["checkups"] = "Bi‑annual health screening"
        return plan
