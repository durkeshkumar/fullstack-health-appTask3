# 🏥 Full Stack Health App

A complete full-stack web application built using **FastAPI (Backend)** and **React (Frontend)** for managing doctors, patients, and appointments with real-time updates.

---

## 🚀 Features

### 🔹 Core Features
- Doctor Management (Add, View)
- Patient Management (Add, View)
- Appointment Booking System
- Update Appointment Status

---

### 🔹 Frontend (React)
- Login Page (Basic Authentication)
- Doctor Listing
- Patient Listing
- Appointment Booking UI
- Auto-refresh UI after updates

---

### 🔹 Real-Time (WebSocket)
- Instant notification when a new appointment is booked
- Live updates without page refresh

---

### 🔹 File Upload
- Upload patient reports/documents
- Store files locally
- View/download uploaded files

---

### 🔹 Backend (FastAPI)
- REST APIs with proper routing
- Modular structure:
  - routers/
  - models/
  - schemas/
  - services/
- SQLite database integration
- CORS enabled

---

### 🔹 UI Improvements
- Modern toast notifications (react-toastify)
- Clean and simple interface

---

## 🛠 Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- SQLite
- WebSockets

### Frontend
- React
- Axios
- React Toastify

---

## 📂 Project Structure
fullstack-health-app/
│
├── backend/
│ ├── main.py
│ ├── database.py
│ ├── routers/
│ ├── models/
│ ├── schemas/
│ ├── services/
│ ├── uploads/
│ └── venv/
│
├── frontend/
│ ├── src/
│ │ ├── pages/
│ │ ├── api/
│ │ └── App.js
│ └── package.json
│
└── README.md


---

## ▶️ How to Run the Project

### 🔹 1. Backend Setup

```bash
cd backend
source venv/Scripts/activate
python -m uvicorn main:app --reload
http://127.0.0.1:8000

http://127.0.0.1:8000/docs

🔹 2. Frontend Setup
cd frontend
npm install
npm start

Frontend will run at:

http://localhost:3000