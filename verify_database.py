
from app.db.database import SessionLocal
from app.db.models import Agency


db = SessionLocal()

try:

    agencies = db.query(Agency).all()

    for agency in agencies:

        print("\n" + "=" * 50)

        print("AGENCY:", agency.name)
        print("ID:", agency.id)

        print("\nVEHICLES:")

        for vehicle in agency.vehicles:

            print(
                vehicle.name,
                "| Passengers:",
                vehicle.max_passengers,
                "| Daily Rate: $",
                vehicle.daily_rate
            )

        print("\nPOLICIES:")

        for policy in agency.policies:

            print(
                policy.category,
                ":",
                policy.content
            )

finally:

    db.close()
