
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Agency
from app.schemas.agency import AgencyResponse

router = APIRouter(
    prefix="/agencies",
    tags=["Agencies"]
)

@router.get("/", response_model=list[AgencyResponse])
def get_agencies(
    db: Session = Depends(get_db)
):

    return db.query(Agency).all()

@router.get(
    "/{agency_id}",
    response_model=AgencyResponse
)
def get_agency(
    agency_id: str,
    db: Session = Depends(get_db)
):

    agency = db.query(Agency).filter(
        Agency.id == agency_id
    ).first()

    if not agency:

        raise HTTPException(
            status_code=404,
            detail="Agency not found."
        )

    return agency