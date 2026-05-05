"""Health Info API."""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from ..services.health_info_service import HealthInfoService
from ..models.health_info import HealthInfoCreate, HealthInfoOut

router = APIRouter()

@router.post("/", response_model=HealthInfoOut)
async def create_health_info(info: HealthInfoCreate):
    return HealthInfoService.create(info)

@router.get("/", response_model=List[HealthInfoOut])
async def list_health_info():
    return HealthInfoService.list_all()

@router.get("/{info_id}", response_model=HealthInfoOut)
async def get_health_info(info_id: int):
    info = HealthInfoService.get_by_id(info_id)
    if not info:
        raise HTTPException(status_code=404, detail="Health info not found")
    return info

@router.delete("/{info_id}")
async def delete_health_info(info_id: int):
    success = HealthInfoService.delete(info_id)
    if not success:
        raise HTTPException(status_code=404, detail="Health info not found")
    return {"detail": "Deleted"}
