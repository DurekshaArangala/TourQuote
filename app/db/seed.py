
from decimal import Decimal

from app.db.database import SessionLocal, init_db
from app.db.models import Agency, Vehicle, Policy


def seed_database(db):

    # ==================================
    # AGENCY 1
    # ==================================

    agency1 = db.query(Agency).filter(
        Agency.id == "ceylon_heritage"
    ).first()

    if not agency1:

        agency1 = Agency(
            id="ceylon_heritage",
            name="Ceylon Heritage Rides",
            whatsapp_tone="Friendly, warm and professional",
            whatsapp_signature="Best regards, Ceylon Heritage Rides"
        )

        db.add(agency1)
        db.flush()

        # Vehicles
        db.add_all([

            Vehicle(
                agency_id="ceylon_heritage",
                name="Toyota Prius",
                vehicle_type="Sedan",
                max_passengers=3,
                daily_rate=Decimal("65.00")
            ),

            Vehicle(
                agency_id="ceylon_heritage",
                name="Toyota KDH Flat Roof",
                vehicle_type="Van",
                max_passengers=6,
                daily_rate=Decimal("95.00")
            )

        ])

        # Policies
        db.add_all([

            Policy(
                agency_id="ceylon_heritage",
                category="Inclusions",
                content=(
                    "Fuel, English-speaking chauffeur-guide, "
                    "driver accommodation, highway tolls, "
                    "and parking fees."
                )
            ),

            Policy(
                agency_id="ceylon_heritage",
                category="Exclusions",
                content=(
                    "Hotel rooms, attraction entrance tickets "
                    "such as Sigiriya and Yala, and meals."
                )
            ),

            Policy(
                agency_id="ceylon_heritage",
                category="Cancellation Policy",
                content=(
                    "Free cancellation up to 7 days before arrival. "
                    "A 50% fee applies within 7 days."
                )
            ),

            Policy(
                agency_id="ceylon_heritage",
                category="Child Seats",
                content=(
                    "Child seats are available free of charge "
                    "upon advance request."
                )
            )

        ])

    # ==================================
    # AGENCY 2
    # ==================================

    agency2 = db.query(Agency).filter(
        Agency.id == "southern_coast"
    ).first()

    if not agency2:

        agency2 = Agency(
            id="southern_coast",
            name="Southern Coast Tours",
            whatsapp_tone="Helpful, welcoming and professional",
            whatsapp_signature="Best regards, Southern Coast Tours"
        )

        db.add(agency2)
        db.flush()

        # Vehicles
        db.add_all([

            Vehicle(
                agency_id="southern_coast",
                name="Suzuki Wagon R",
                vehicle_type="Compact",
                max_passengers=2,
                daily_rate=Decimal("50.00")
            ),

            Vehicle(
                agency_id="southern_coast",
                name="Toyota KDH High Roof",
                vehicle_type="Van",
                max_passengers=9,
                daily_rate=Decimal("120.00")
            )

        ])

        # Policies
        db.add_all([

            Policy(
                agency_id="southern_coast",
                category="Inclusions",
                content=(
                    "Fuel, driver charges, and airport "
                    "pickup and drop-off."
                )
            ),

            Policy(
                agency_id="southern_coast",
                category="Exclusions",
                content=(
                    "Highway tolls, parking fees, entrance tickets, "
                    "and driver accommodation. Driver accommodation "
                    "is billed at $15 per night if not provided "
                    "by the hotel."
                )
            ),

            Policy(
                agency_id="southern_coast",
                category="Cancellation Policy",
                content=(
                    "A non-refundable 20% deposit is required "
                    "to confirm booking. Free date changes are "
                    "available up to 48 hours prior."
                )
            ),

            Policy(
                agency_id="southern_coast",
                category="Specialty",
                content=(
                    "Offers discounted Bentota river safari "
                    "and Mirissa whale-watching add-ons."
                )
            )

        ])

    db.commit()

    print("Database seed completed successfully!")


if __name__ == "__main__":

    init_db()

    db = SessionLocal()

    try:
        seed_database(db)

    finally:
        db.close()
