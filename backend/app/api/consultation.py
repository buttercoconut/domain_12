"""Consultation API."""
from fastapi import APIRouter, HTTPException
from typing import List
from ..services.consultation_service import ConsultationService
from ..models.consultation import ConsultationCreate, ConsultationOut

router = APIRouter()

@router.post("/", response_model=ConsultationOut)
async def schedule_consult(consult: ConsultationCreate):
    return ConsultationService.schedule(consult)

@router.get("/", response_model=List[ConsultationOut])
async def list_consults():
    return ConsultationService.list_all()

@router.get("/{consult_id}", response_model=ConsultationOut)
async def get_consult(consult_id: int):
    consult = ConsultationService.get_by_id(consult_id)
    if not consult:
        raise HTTPException(status_code=404, detail="Consultation not found")
    return consult

@router.delete("/{consult_id}")
async def cancel_consult(consult_id: int):
    success = ConsultationService.cancel(consult_id)
    if not success:
        raise HTTPException(status_code=404, detail="Consultation not found")
    return {"detail": "Cancelled"}
