from typing import List

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.core.auth import get_current_user


router = APIRouter()


class IncidentCreate(BaseModel):
    type: str
    description: str
    latitude: float
    longitude: float


class IncidentOut(BaseModel):
    id: int
    type: str
    description: str
    latitude: float
    longitude: float


@router.post("/", response_model=IncidentOut)
async def create_incident(payload: IncidentCreate, user=Depends(get_current_user)):
    # TODO: persist to DB
    return IncidentOut(
        id=1,
        type=payload.type,
        description=payload.description,
        latitude=payload.latitude,
        longitude=payload.longitude,
    )


@router.get("/", response_model=List[IncidentOut])
async def list_incidents(user=Depends(get_current_user)):
    # TODO: query from DB with filters
    return []
