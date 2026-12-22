
from app.db.models import Agency, Policy

from app.services.llm_service import answer_question

def get_agency_answer(db, agency_id, question):

    # Retrieve only the requested agency
    agency = db.query(Agency).filter(
        Agency.id == agency_id
    ).first()

    if not agency:
        raise ValueError("Agency not found.")

    # Retrieve only this agency's policies
    policies = db.query(Policy).filter(
        Policy.agency_id == agency_id
    ).all()

    if not policies:

        return (
            "Sorry, our records do not currently contain "
            "the information needed to answer this question."
        )

    # Build context using only this agency's records
    context = "\n".join(
        [
            policy.category + ": " + policy.content
            for policy in policies
        ]
    )

    # Ask AI using the restricted context
    return answer_question(
        agency_name=agency.name,
        agency_context=context,
        question=question
    )