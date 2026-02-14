from typing import List, Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Session
from sqlalchemy import func, and_

from app.models.traffic_ssb import TrafficSsb
from app.schemas.ssb_schema import LocationCreate, LocationUpdate

def create_location(db: Session, payload: LocationCreate) -> TrafficSsb:
    location = TrafficSsb(
        city=payload.city,
        location=payload.location,
        sub_location=payload.sub_location,
        state_name=payload.state_name,
        client_info=payload.client_info,
        is_available=payload.is_available,
        available_from=payload.available_from,
        tags=payload.tags,
        comments=payload.comments
    )

    db.add(location)
    db.commit()
    db.refresh(location)
    return location

def get_location_by_id(db: Session, location_id: UUID) -> Optional[TrafficSsb]:
    return db.query(TrafficSsb).filter(TrafficSsb.id == location_id).first()

def update_location(db: Session, location: TrafficSsb, payload: LocationUpdate) -> TrafficSsb:
    update_data = payload.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(location, field, value)

    db.commit()
    db.refresh(location)
    return location

def list_locations(
    db: Session,
    city: Optional[str] = None,
    state_name: Optional[str] = None,
    is_available: Optional[bool] = None,
    from_date: Optional[datetime] = None,
    to_date: Optional[datetime] = None,
    skip: int = 0,
    limit: int = 50
) -> List[TrafficSsb]:

    filters = []

    if city:
        filters.append(TrafficSsb.city == city)

    if state_name:
        filters.append(TrafficSsb.state_name == state_name)

    if is_available is not None:
        filters.append(TrafficSsb.is_available == is_available)

    if from_date:
        filters.append(TrafficSsb.available_from >= from_date)

    if to_date:
        filters.append(TrafficSsb.available_from <= to_date)

    return (
        db.query(TrafficSsb)
        .filter(and_(*filters))
        .order_by(TrafficSsb.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

def delete_location_by_id(db: Session, location_id: UUID) -> None:
    location = get_location_by_id(db, location_id)
    if location:
        db.delete(location)
        db.commit()

def get_location_summary_by_city(db: Session) -> List[dict]:
    return (
        db.query(
            TrafficSsb.city,
            func.count(TrafficSsb.id).label("total_locations"),
            func.sum(func.case([(TrafficSsb.is_available == True, 1)], else_=0)).label("available_locations")
        )
        .group_by(TrafficSsb.city)
        .all()
    )

def get_location_summary_by_state(db: Session) -> List[dict]:
    return (
        db.query(
            TrafficSsb.state_name,
            func.count(TrafficSsb.id).label("total_locations"),
            func.sum(func.case([(TrafficSsb.is_available == True, 1)], else_=0)).label("available_locations")
        )
        .group_by(TrafficSsb.state_name)
        .all()
    )

def get_overall_location_summary(db: Session) -> dict:
    total_locations = db.query(func.count(TrafficSsb.id)).scalar()
    available_locations = db.query(func.sum(func.case([(TrafficSsb.is_available == True, 1)], else_=0))).scalar()

    return {
        "total_locations": total_locations,
        "available_locations": available_locations
    }
