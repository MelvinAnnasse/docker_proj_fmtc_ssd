from typing import Optional
from uuid import UUID
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.ssb_schema import (
    LocationCreate,
    LocationUpdate,
    LocationResponse,
    LocationCreateResponse,
    LocationListResponse
)
from app.crud.ssb_crud import (
    create_location,
    get_location_by_id,
    list_locations,
    update_location,
    delete_location_by_id
)

router = APIRouter(
    prefix="/locations",
    tags=["Locations"]
)

@router.post(
    "",
    response_model=LocationCreateResponse,
    status_code=status.HTTP_201_CREATED
)
def create_location_api(
    payload: LocationCreate,
    db: Session = Depends(get_db)
):
    location = create_location(db, payload)
    return {
        "id": location.id,
        "message": "Location created successfully"
    }

@router.get(
    "/{location_id}",
    response_model=LocationResponse
)
def get_location_api(
    location_id: UUID,
    db: Session = Depends(get_db)
):
    location = get_location_by_id(db, location_id)
    if not location:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )
    return location

@router.get(
    "",
    response_model=LocationListResponse
)
def list_locations_api(
    city: Optional[str] = None,
    state_name: Optional[str] = None,
    is_available: Optional[bool] = None,
    from_date: Optional[datetime] = None,
    to_date: Optional[datetime] = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    locations = list_locations(
        db=db,
        city=city,
        state_name=state_name,
        is_available=is_available,
        from_date=from_date,
        to_date=to_date,
        skip=skip,
        limit=limit
    )

    return {
        "count": len(locations),
        "data": locations
    }

@router.put(
    "/{location_id}",
    response_model=LocationResponse
)
def update_location_api(
    location_id: UUID,
    payload: LocationUpdate,
    db: Session = Depends(get_db)
):
    location = get_location_by_id(db, location_id)
    if not location:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )

    updated_location = update_location(db, location, payload)
    return updated_location

@router.delete(
    "/{expense_id}",
    status_code=status.HTTP_200_OK
)
def delete_location_api(
    location_id: UUID,
    db: Session = Depends(get_db)
):
    location = get_location_by_id(db, location_id)
    if not location:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found"
        )

    delete_location_by_id(db, location_id)
    return {"message": "Location deleted successfully"}
