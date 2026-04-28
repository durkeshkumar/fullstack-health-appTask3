from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.appointment import Appointment
from schemas.appointment import AppointmentCreate, AppointmentResponse

from utils.websocket_manager import manager

router = APIRouter()


# ✅ DB connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔥 CREATE APPOINTMENT WITH REAL-TIME NOTIFICATION
@router.post("/", response_model=AppointmentResponse)
async def create_appointment(data: AppointmentCreate, db: Session = Depends(get_db)):

    appointment = Appointment(
        doctor_id=data.doctor_id,
        patient_id=data.patient_id,
        appointment_date=data.appointment_date
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    # 🔥 REAL-TIME MESSAGE
    await manager.send_message(
        f"New appointment: Doctor {appointment.doctor_id} - Patient {appointment.patient_id}"
    )

    return appointment


# ✅ Get all appointments
@router.get("/", response_model=list[AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()


# ✅ Filter by doctor
@router.get("/doctor/{doctor_id}", response_model=list[AppointmentResponse])
def get_by_doctor(doctor_id: int, db: Session = Depends(get_db)):
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()


# ✅ Filter by patient
@router.get("/patient/{patient_id}", response_model=list[AppointmentResponse])
def get_by_patient(patient_id: int, db: Session = Depends(get_db)):
    return db.query(Appointment).filter(Appointment.patient_id == patient_id).all()


# 🔥 UPDATE STATUS WITH REAL-TIME NOTIFICATION
@router.put("/{appointment_id}")
async def update_status(appointment_id: int, status: str, db: Session = Depends(get_db)):

    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    appointment.status = status
    db.commit()

    # 🔥 SEND UPDATE EVENT
    await manager.send_message(
        f"Appointment {appointment_id} updated to {status}"
    )

    return {"message": "Status updated"}