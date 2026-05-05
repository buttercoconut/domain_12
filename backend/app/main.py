# app/main.py (updated to include router)
from fastapi import FastAPI
from .api import health_plan_router

app = FastAPI(title="Health Info Service")

app.include_router(health_plan_router)

@app.get("/")
async def read_root():
    return {"message": "Health Info Service is running"}
