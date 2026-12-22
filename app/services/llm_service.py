
import json
import logging

from groq import Groq

from app.core.config import settings
from app.core.prompts import (
    TRIP_EXTRACTION_PROMPT,
    WHATSAPP_REPLY_PROMPT,
    QA_PROMPT
)

logger = logging.getLogger(__name__)

# ---------------------------------
# Create Groq client
# ---------------------------------

def get_client():

    if not settings.groq_api_key:
        raise RuntimeError(
            "Groq API key is missing. Check your .env file."
        )

    return Groq(api_key=settings.groq_api_key)

# ---------------------------------
# Call Groq LLM
# ---------------------------------

def call_llm(prompt, temperature=0.2):

    if not settings.llm_model:
        raise RuntimeError(
            "LLM_MODEL is missing in .env."
        )

    try:
        client = get_client()

        response = client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=temperature
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError(
                "The AI returned an empty response."
            )

        return content.strip()

    except Exception:
        logger.exception("Groq API request failed")
        raise

# ---------------------------------
# Extract JSON from AI response
# ---------------------------------

def parse_json_response(response):

    if not response:
        raise RuntimeError(
            "AI returned an empty JSON response."
        )

    cleaned = response.strip()

    # Remove Markdown code fences if the AI adds them.
    if cleaned.startswith("```"):

        lines = cleaned.splitlines()

        if lines and lines[0].startswith("```"):
            lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        cleaned = "\n".join(lines).strip()

    try:
        data = json.loads(cleaned)

    except json.JSONDecodeError as exc:

        logger.error(
            "Invalid JSON returned by AI: %s",
            cleaned
        )

        raise RuntimeError(
            "AI returned invalid JSON. Please try again."
        ) from exc

    if not isinstance(data, dict):
        raise RuntimeError(
            "AI response must be a JSON object."
        )

    return data

# ---------------------------------
# Extract trip information
# ---------------------------------

def extract_trip_details(message):

    if not message or not message.strip():
        raise ValueError(
            "Tourist message cannot be empty."
        )

    try:
        prompt = TRIP_EXTRACTION_PROMPT.format(
            message=message
        )

    except (KeyError, ValueError, IndexError) as exc:

        logger.exception(
            "Trip extraction prompt formatting failed"
        )

        raise RuntimeError(
            "Trip extraction prompt contains an invalid "
            "formatting placeholder. Check prompts.py."
        ) from exc

    response = call_llm(prompt)

    data = parse_json_response(response)

    passengers = data.get("passengers")
    days = data.get("days")

    # Normalize numeric values.
    # Reject booleans and unexpected types.
    if isinstance(passengers, bool) or not isinstance(passengers, int):
        passengers = None

    if isinstance(days, bool) or not isinstance(days, int):
        days = None

    return {
        "passengers": passengers,
        "days": days,
        "arrival_date": data.get("arrival_date"),
        "destinations": data.get("destinations") or [],
        "requested_vehicle_type": data.get(
            "requested_vehicle_type"
        ),
        "special_requests": data.get("special_requests") or [],
        "missing_information": data.get(
            "missing_information"
        ) or []
    }

# ---------------------------------
# Generate WhatsApp reply
# ---------------------------------

def generate_whatsapp_reply(
    agency,
    trip_details,
    price_breakdown,
    warnings
):

    try:

        prompt = WHATSAPP_REPLY_PROMPT.format(
            agency_name=agency.name,
            agency_tone=agency.whatsapp_tone,
            agency_signature=agency.whatsapp_signature,
            trip_details=json.dumps(
                trip_details,
                indent=2
            ),
            price_breakdown=json.dumps(
                {
                    "price": price_breakdown,
                    "warnings": warnings
                },
                indent=2
            )
        )

    except (KeyError, ValueError, IndexError) as exc:

        logger.exception(
            "WhatsApp prompt formatting failed"
        )

        raise RuntimeError(
            "WhatsApp prompt contains an invalid "
            "formatting placeholder. Check prompts.py."
        ) from exc

    return call_llm(
        prompt,
        temperature=0.5
    )

# ---------------------------------
# Answer agency questions
# ---------------------------------

def answer_question(
    agency_name,
    agency_context,
    question
):

    try:

        prompt = QA_PROMPT.format(
            agency_name=agency_name,
            agency_context=agency_context,
            question=question
        )

    except (KeyError, ValueError, IndexError) as exc:

        logger.exception(
            "Q&A prompt formatting failed"
        )

        raise RuntimeError(
            "Q&A prompt contains an invalid "
            "formatting placeholder. Check prompts.py."
        ) from exc

    return call_llm(
        prompt,
        temperature=0.2
    )