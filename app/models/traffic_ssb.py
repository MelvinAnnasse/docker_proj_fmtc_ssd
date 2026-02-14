import uuid
from sqlalchemy import (
    Column,
    String,
    DateTime,
    Enum,
    Boolean,
    ARRAY,
    func,
    Numeric
)
from sqlalchemy.dialects.postgresql import UUID
# from sqlalchemy.ext.declarative import declarative_base
from app.db.engine import Base

# -----------------------
# ENUM DEFINITIONS
# -----------------------

CityNameEnum = Enum(
    "Bangalore",
    "Mysore",
    "Mangalore",
    "Hyderabad",
    "Tirupati",
    "Chennai",
    "Madurai",
    "Coimbatore",
    "Trichy",
    "Pondicherry",
    "Cochin",
    name="city_name_enum"
)

StateNameEnum = Enum(
    "Karnataka",
    "TamilNadu",
    "Pondicherry",
    "Telangana",
    "AndhraPradesh",
    "Kerala",
    name="state_type_enum"
)


# -----------------------
# SSB Location MODEL
# -----------------------

class TrafficSsb(Base):
    __tablename__ = "traffic_ssb"

    # Primary Key
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )

    # City Name
    city = Column(
        CityNameEnum,
        nullable=False
    )

    # Location Name
    location = Column(
        String(500),
        nullable=False
    )

    # SubLocation Name
    sub_location = Column(
        String(500),
        nullable=False
    )

    # state Name
    state_name = Column(
        StateNameEnum,
        nullable=False
    )

    # clientinfo
    client_info = Column(
        String(500),
        nullable=True
    )

    # isAvailable
    is_available = Column(
        Boolean,
        default=False,
        nullable=False
    )

    # availableDate
    available_from = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Date on which the location is available"
    )

    tags = Column(
        ARRAY(String),
        nullable=True,
        comment="Tags for grouping/filtering transactions"
    )

    comments = Column(
        String(500),
        nullable=True
    )

    # Audit Fields
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    is_deleted = Column(
        Boolean,
        default=False,
        nullable=False
    )

    # -----------------------
    # REPRESENTATION
    # -----------------------

    # def __repr__(self) -> str:
    #     return (
    #         f"<Expense(id={self.id}, "
    #         f"expense_type={self.expense_type}, "
    #         f"transaction_type={self.transaction_type}, "
    #         f"mode={self.transaction_mode}, "
    #         f"account={self.account})>"
    #     )
