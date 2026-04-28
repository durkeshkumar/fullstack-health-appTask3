from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from database import Base, engine

from fastapi.middleware.cors import CORSMiddleware
from routers import doctor, patient, appointment, auth, upload

from models import doctor as doctor_model
from models import patient as patient_model
from models import appointment as appointment_model

from fastapi.staticfiles import StaticFiles
from utils.websocket_manager import manager   # ✅ correct import

# ✅ IMPORTANT
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# create tables
Base.metadata.create_all(bind=engine)

# routers
app.include_router(doctor.router, prefix="/doctors", tags=["Doctors"])
app.include_router(patient.router, prefix="/patients", tags=["Patients"])
app.include_router(appointment.router, prefix="/appointments", tags=["Appointments"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(upload.router, prefix="/upload", tags=["Upload"])

# static files
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def home():
    return {"message": "API running 🚀"}


# 🔥 WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)