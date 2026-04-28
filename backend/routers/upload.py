from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
import shutil, os

from database import SessionLocal
from models.patient import Patient

router = APIRouter()
os.makedirs("uploads", exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def upload_file(
    patient_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    try:
        file_path = f"uploads/{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        patient = db.query(Patient).filter(Patient.id == patient_id).first()

        if not patient:
            return {"error": "Patient not found"}

        patient.report_file = file.filename
        db.commit()

        return {"filename": file.filename}

    except Exception as e:
        return {"error": str(e)}