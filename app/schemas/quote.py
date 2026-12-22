
from pydantic import BaseModel, Field
from typing import Any

class QuoteRequest(BaseModel):

    agency_id: str = Field(min_length=1)

    tourist_message: str = Field(
        min_length=5,
        max_length=5000
    )

class QuoteResponse(BaseModel):

    status: str

    agency: str

    trip_details: dict[str, Any]

    price_breakdown: dict[str, Any] | None

    warnings: list[str]

    missing_information: list[str]

    whatsapp_message: str