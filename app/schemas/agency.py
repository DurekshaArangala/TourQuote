
from decimal import Decimal

from pydantic import BaseModel, ConfigDict

class VehicleResponse(BaseModel):

    id: int
    name: str
    vehicle_type: str
    max_passengers: int
    daily_rate: Decimal

    model_config = ConfigDict(from_attributes=True)

class PolicyResponse(BaseModel):

    id: int
    category: str
    content: str

    model_config = ConfigDict(from_attributes=True)

class AgencyResponse(BaseModel):

    id: str
    name: str
    whatsapp_tone: str
    whatsapp_signature: str

    vehicles: list[VehicleResponse]
    policies: list[PolicyResponse]

    model_config = ConfigDict(from_attributes=True)