from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.doctor import Doctor
from schemas.doctor import DoctorCreate, DoctorResponse

router = APIRouter()


# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ➤ Create Doctor
@router.post("/", response_model=DoctorResponse)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    db_doctor = Doctor(**doctor.dict())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor


# ➤ Get Doctors with Pagination
@router.get("/", response_model=list[DoctorResponse])
def get_doctors(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    doctors = db.query(Doctor).offset(skip).limit(limit).all()
    return doctors