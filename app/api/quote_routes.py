
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.quote import QuoteRequest, QuoteResponse
from app.services.quote_service import generate_quote

logger = logging.getLogger(__name__)

router = APIRouter(
    tags=["Quotes"]
)


@router.post(
    "/generate-quote",
    response_model=QuoteResponse
)
def create_quote(
    request: QuoteRequest,
    db: Session = Depends(get_db)
):
    try:
        result = generate_quote(
            db=db,
            agency_id=request.agency_id,
            tourist_message=request.tourist_message
        )

        return result

    except ValueError as exc:
        logger.warning("Quote validation error: %s", exc)

        raise HTTPException(
            status_code=404,
            detail=str(exc)
        )

    except RuntimeError as exc:
        logger.error("Quote generation service error: %s", exc)

        raise HTTPException(
            status_code=503,
            detail=str(exc)
        )

    except Exception:
        logger.exception("Unexpected error during quote generation")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while generating the quotation."
        )

