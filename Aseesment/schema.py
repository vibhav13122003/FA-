from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date

# ---------------- PATIENT ----------------

class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    dob: date
    notes: Optional[str] = None


class PatientOut(PatientCreate):
    id: int

    model_config = {"from_attributes": True}


# ---------------- APPOINTMENT ----------------

class AppointmentCreate(BaseModel):
    patient_id: int
    scheduled_at: date
    reason: Optional[str] = None



class AppointmentOut(AppointmentCreate):
    id: int
    status: Optional[str]

    model_config = {"from_attributes": True}
