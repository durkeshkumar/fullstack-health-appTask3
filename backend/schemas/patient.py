from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    age: int
    phone: str
    report_file: str | None = None

class PatientResponse(PatientCreate):
    id: int

    class Config:
        from_attributes = True