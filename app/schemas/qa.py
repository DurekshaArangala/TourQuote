
from pydantic import BaseModel, Field

class QARequest(BaseModel):

    agency_id: str = Field(min_length=1)

    question: str = Field(
        min_length=3,
        max_length=2000
    )

class QAResponse(BaseModel):

    agency: str

    question: str

    answer: str