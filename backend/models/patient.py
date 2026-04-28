from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    phone = Column(String)
    report_file = Column(String, nullable=True)

    appointments = relationship("Appointment", back_populates="patient")