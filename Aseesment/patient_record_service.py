from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import Base, engine, SessionLocal
from models import Patient
from schema import PatientCreate, PatientOut
from seed_db import seed

app = FastAPI()

Base.metadata.create_all(bind=engine)
seed()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/patients/", response_model=list[PatientOut])
def list_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()


@app.put("/patients/{patient_id}", response_model=PatientOut)
def update_patient(
    patient_id: int,
    payload: PatientCreate,
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.first_name = payload.first_name
    patient.last_name = payload.last_name
    patient.dob = payload.dob
    patient.notes = payload.notes

    try:
        db.commit()
        db.refresh(patient)
        return patient
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Patient with same name and dob already exists"
        )
