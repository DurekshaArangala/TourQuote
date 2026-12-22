
from decimal import Decimal

from app.db.models import Agency, Vehicle

from app.services.llm_service import (
    extract_trip_details,
    generate_whatsapp_reply
)

def generate_quote(db, agency_id, tourist_message):

    # 1. Find the requested agency
    agency = db.query(Agency).filter(
        Agency.id == agency_id
    ).first()

    if not agency:
        raise ValueError("Agency not found.")

    # 2. Extract trip details using AI
    trip = extract_trip_details(tourist_message)

    passengers = trip.get("passengers")
    days = trip.get("days")

    # 3. Validate essential information
    missing = []

    if not isinstance(passengers, int) or isinstance(passengers, bool) or passengers <= 0:
        missing.append("Number of passengers")

    if not isinstance(days, int) or isinstance(days, bool) or days <= 0:
        missing.append("Number of travel days")

    if missing:

        return {
            "status": "needs_information",
            "agency": agency.name,
            "trip_details": trip,
            "price_breakdown": None,
            "warnings": [],
            "missing_information": missing,
            "whatsapp_message": (
                "Thank you for contacting "
                + agency.name
                + "! Could you please confirm "
                + " and ".join(missing).lower()
                + " so we can prepare your quotation?"
            )
        }

    # 4. Retrieve only this agency's vehicles
    vehicles = db.query(Vehicle).filter(
        Vehicle.agency_id == agency_id
    ).all()

    if not vehicles:
        raise ValueError("No vehicles found for this agency.")

    # 5. Find vehicles with enough passenger capacity
    eligible_vehicles = [
        vehicle
        for vehicle in vehicles
        if vehicle.max_passengers >= passengers
    ]

    if not eligible_vehicles:

        return {
            "status": "vehicle_unavailable",
            "agency": agency.name,
            "trip_details": trip,
            "price_breakdown": None,
            "warnings": [
                "No available vehicle can accommodate "
                + str(passengers)
                + " passengers."
            ],
            "missing_information": [],
            "whatsapp_message": (
                "Thank you for contacting "
                + agency.name
                + ". Unfortunately, we cannot currently "
                + "confirm a suitable vehicle for your "
                + str(passengers)
                + " passengers. Please contact our team "
                + "to discuss alternatives."
            )
        }

    # 6. Match the requested vehicle type
    requested_type = (
        trip.get("requested_vehicle_type") or ""
    ).lower()

    matching_vehicles = [
        vehicle
        for vehicle in eligible_vehicles
        if vehicle.vehicle_type.lower() in requested_type
        or requested_type in vehicle.vehicle_type.lower()
    ]

    warnings = []

    if matching_vehicles:

        selected_pool = matching_vehicles

    else:

        selected_pool = eligible_vehicles

        if requested_type:

            warnings.append(
                "The requested vehicle type was unavailable "
                "or unsuitable. An eligible alternative "
                "was selected."
            )

    # 7. Select the smallest eligible vehicle
    selected_vehicle = min(
        selected_pool,
        key=lambda vehicle: (
            vehicle.max_passengers,
            vehicle.daily_rate
        )
    )

    # 8. Check whether AC availability is confirmed
    special_requests = trip.get("special_requests") or []

    if any(
        "ac" in str(request).lower()
        for request in special_requests
    ):

        warnings.append(
            "The database does not confirm AC availability "
            "for the selected vehicle. Please verify this "
            "with the agency before confirming."
        )

    # 9. Calculate price using Python
    daily_rate = Decimal(str(selected_vehicle.daily_rate))

    total_price = daily_rate * Decimal(days)

    price_breakdown = {
        "vehicle": selected_vehicle.name,
        "vehicle_type": selected_vehicle.vehicle_type,
        "passenger_capacity": selected_vehicle.max_passengers,
        "passengers": passengers,
        "days": days,
        "daily_rate": float(daily_rate),
        "total_price": float(total_price),
        "currency": "USD",
        "calculation": (
            str(days)
            + " days x $"
            + str(daily_rate)
            + " = $"
            + str(total_price)
        )
    }

    # 10. Generate WhatsApp response using AI
    try:

        whatsapp_message = generate_whatsapp_reply(
            agency=agency,
            trip_details=trip,
            price_breakdown=price_breakdown,
            warnings=warnings
        )

    except Exception:

        whatsapp_message = (
            "Thank you for contacting "
            + agency.name
            + "!\n\n"
            + "Your estimated tour quotation is $"
            + str(total_price)
            + " USD for "
            + str(days)
            + " days using "
            + selected_vehicle.name
            + ".\n\n"
            + agency.whatsapp_signature
        )

        warnings.append(
            "AI message generation failed. "
            "A standard quotation message was generated."
        )

    # 11. Return structured response
    return {
        "status": "success",
        "agency": agency.name,
        "trip_details": trip,
        "price_breakdown": price_breakdown,
        "warnings": warnings,
        "missing_information": [],
        "whatsapp_message": whatsapp_message
    }