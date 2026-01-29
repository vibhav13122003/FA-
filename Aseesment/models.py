from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    notes = Column(Text)

    __table_args__ = (
        UniqueConstraint("first_name", "last_name", "dob", name="uq_patient_name_dob"),
    )

    appointments = relationship("Appointment", back_populates="patient")


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    scheduled_at = Column(Date, nullable=False)
    reason = Column(String)
    status = Column(String, default="scheduled")

    patient = relationship("Patient", back_populates="appointments")
