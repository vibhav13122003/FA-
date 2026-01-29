from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import Appointment, Patient
from schema import AppointmentCreate, AppointmentOut

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/appointments/", response_model=AppointmentOut)
def create_appointment(
    payload: AppointmentCreate,
    db: Session = Depends(get_db)
):
    patient=db.query(Patient).filter(Patient.id==payload.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404,detail="Not found")
    patient_same_date=db.query(Appointment).filter(
        Appointment.patient_id==payload.patient_id,Appointment.scheduled_at==payload.scheduled_at).first()
    if patient_same_date:
        raise   HTTPException(status_code=409,detail="Same date")
    patient_before=db.query(Appointment).filter(
        Appointment.patient_id==payload.patient_id).first()
    if patient_before:
        patient_before.scheduled_at=payload.scheduled_at
        patient_before.reason=payload.reason
        patient_before.status="scheduled"
        db.commit()
        return patient_before
    new_pt=Appointment(**payload.__dict__,status="scheduled")
    db.add(new_pt)
    db.commit()
    db.refresh(new_pt)
    return new_pt





@app.get("/appointments/", response_model=list[AppointmentOut])
def list_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()
