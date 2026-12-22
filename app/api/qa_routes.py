
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.schemas.qa import QARequest, QAResponse

from app.services.qa_service import get_agency_answer

router = APIRouter(
    prefix="/quote-qa",
    tags=["Tourist Q&A"]
)

@router.post("/", response_model=QAResponse)
def ask_question(
    request: QARequest,
    db: Session = Depends(get_db)
):

    try:

        # Check requested agency
        from app.db.models import Agency

        agency = db.query(Agency).filter(
            Agency.id == request.agency_id
        ).first()

        if not agency:

            raise HTTPException(
                status_code=404,
                detail="Agency not found."
            )

        answer = get_agency_answer(
            db=db,
            agency_id=request.agency_id,
            question=request.question
        )

        return {
            "agency": agency.name,
            "question": request.question,
            "answer": answer
        }

    except ValueError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc)
        )

    except RuntimeError as exc:

        raise HTTPException(
            status_code=503,
            detail=str(exc)
        )

    except HTTPException:
        raise

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to answer the question."
        )