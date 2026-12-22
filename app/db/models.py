
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Numeric,
    Text
)

from sqlalchemy.orm import relationship

from app.db.database import Base


# --------------------------------
# Agency Table
# --------------------------------

class Agency(Base):

    __tablename__ = "agencies"

    id = Column(String, primary_key=True, index=True)

    name = Column(String, nullable=False)

    whatsapp_tone = Column(
        String,
        default="Friendly and professional"
    )

    whatsapp_signature = Column(
        String,
        default="Thank you!"
    )

    # One agency has many vehicles
    vehicles = relationship(
        "Vehicle",
        back_populates="agency",
        cascade="all, delete-orphan"
    )

    # One agency has many policies
    policies = relationship(
        "Policy",
        back_populates="agency",
        cascade="all, delete-orphan"
    )


# --------------------------------
# Vehicle Table
# --------------------------------

class Vehicle(Base):

    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    agency_id = Column(
        String,
        ForeignKey("agencies.id"),
        nullable=False,
        index=True
    )

    name = Column(String, nullable=False)

    vehicle_type = Column(String, nullable=False)

    max_passengers = Column(Integer, nullable=False)

    daily_rate = Column(Numeric(10, 2), nullable=False)

    agency = relationship(
        "Agency",
        back_populates="vehicles"
    )


# --------------------------------
# Policy Table
# --------------------------------

class Policy(Base):

    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, index=True)

    agency_id = Column(
        String,
        ForeignKey("agencies.id"),
        nullable=False,
        index=True
    )

    category = Column(String, nullable=False)

    content = Column(Text, nullable=False)

    agency = relationship(
        "Agency",
        back_populates="policies"
    )
