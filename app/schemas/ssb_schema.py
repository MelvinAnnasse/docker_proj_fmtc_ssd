from datetime import datetime
from typing import List, Optional, Literal
from uuid import UUID
from decimal import Decimal

from pydantic import BaseModel, Field


# -----------------------
# BASE CONFIG
# -----------------------

class BaseSchema(BaseModel):
    model_config = {
        "from_attributes": True,  # ORM compatibility
        "populate_by_name": True
    }


# -----------------------
# ENUM-LIKE CONSTANTS
# -----------------------

CityName = Literal[
    "Bangalore", "Mysore", "Mangalore", "Hyderabad", "Tirupati",
    "Chennai", "Madurai", "Coimbatore", "Trichy", "Pondicherry",
    "Cochin"]

StateName = Literal[
    "Karnataka", "TamilNadu", "Pondicherry", "Telangana",
    "AndhraPradesh", "Kerala"]


# -----------------------
# REQUEST SCHEMAS
# -----------------------

class LocationCreate(BaseSchema):
    city: CityName
    location: str = Field(..., max_length=100)
    sub_location: str = Field(..., max_length=100)
    state_name: StateName
    client_info: Optional[str] = Field(default=None, max_length=100)
    is_available: bool = Field(
        default=False, description="Indicates if the location is currently available")
    available_from: Optional[datetime] = Field(
        default=None, description="Date and time when the location becomes available")
    tags: Optional[List[str]] = None
    comments: Optional[str] = Field(default=None, max_length=500)

class LocationUpdate(BaseSchema):
    client_info: Optional[str] = Field(default=None, max_length=100)
    is_available: Optional[bool] = Field(
        default=None, description="Indicates if the location is currently available")
    available_from: Optional[datetime] = Field(
        default=None, description="Date and time when the location becomes available")
    tags: Optional[List[str]] = None
    comments: Optional[str] = Field(default=None, max_length=500)


# -----------------------
# RESPONSE SCHEMAS
# -----------------------


class LocationResponse(BaseSchema):
    id: UUID
    city: str
    location: str
    sub_location: str
    state_name: str
    client_info: str
    is_available: bool
    available_from: Optional[datetime]
    tags: Optional[List[str]]
    comments: Optional[str]
    created_at: datetime
    updated_at: datetime

class LocationCreateResponse(BaseSchema):
    id: UUID
    message: str = "Location created successfully"

class LocationListResponse(BaseSchema):
    count: int
    data: List[LocationResponse]

# # -----------------------
# # SUMMARY / REPORT SCHEMA
# # -----------------------

# class ExpenseSummaryResponse(BaseSchema):
#     total_income: float
#     total_expense: float
#     net_balance: float
#     by_category: dict[str, float]
#     by_transaction_mode: dict[str, float]

