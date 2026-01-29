from datetime import date
from database import SessionLocal
from models import Patient

def seed():
    db = SessionLocal()

    # 👇 prevent duplicate seeding
    if db.query(Patient).count() > 0:
        db.close()
        return

    patients = [
        Patient(first_name="Alice", last_name="Smith", dob=date(1990,5,24), notes="Diabetic"),
        Patient(first_name="Bob", last_name="Jones", dob=date(1982,11,3), notes="Hypertension"),
        Patient(first_name="Carol", last_name="Taylor", dob=date(1975,7,12), notes="Migraine"),
        Patient(first_name="David", last_name="Brown", dob=date(2000,1,30), notes="Asthma"),
        Patient(first_name="Eve", last_name="Davis", dob=date(1995,9,8), notes="Arthritis"),
    ]

    db.add_all(patients)
    db.commit()
    db.close()
