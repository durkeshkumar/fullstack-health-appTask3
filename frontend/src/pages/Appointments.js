import React, { useEffect, useState } from "react";
import API from "../api/api";

function Appointments() {
  const [doctors, setDoctors] = useState([]);
  const [patients, setPatients] = useState([]);
  const [doctorId, setDoctorId] = useState("");
  const [patientId, setPatientId] = useState("");
  const [loading, setLoading] = useState(false);

  // 🔥 Fetch doctors & patients
  useEffect(() => {
    API.get("/doctors/?skip=0&limit=10")
      .then((res) => {
        console.log("Doctors:", res.data);
        setDoctors(res.data);
      })
      .catch((err) => console.log("Doctor error:", err));

    API.get("/patients/?skip=0&limit=10")
      .then((res) => {
        console.log("Patients:", res.data);
        setPatients(res.data);
      })
      .catch((err) => console.log("Patient error:", err));
  }, []);

  // 🔥 WebSocket (REAL-TIME)
  useEffect(() => {
    const ws = new WebSocket("ws://127.0.0.1:8000/ws");

    ws.onopen = () => {
      console.log("WebSocket Connected");
    };

    ws.onmessage = (event) => {
      alert(event.data); // 🔥 real-time notification
    };

    ws.onerror = (err) => {
      console.log("WebSocket error:", err);
    };

    return () => {
      ws.close();
    };
  }, []);

  // 🔥 Book appointment
  const bookAppointment = async () => {
    if (!doctorId || !patientId) {
      alert("Please select doctor and patient");
      return;
    }

    try {
      setLoading(true);

      await API.post("/appointments/", {
        doctor_id: Number(doctorId),
        patient_id: Number(patientId),
        appointment_date: new Date().toISOString(),
      });

      alert("Appointment booked successfully ✅");

      setDoctorId("");
      setPatientId("");

    } catch (err) {
      console.error(err);
      alert("Error booking appointment ❌");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Book Appointment</h2>

      {/* Doctor Dropdown */}
      <select
        value={doctorId}
        onChange={(e) => setDoctorId(e.target.value)}
      >
        <option value="">Select Doctor</option>
        {doctors.map((d) => (
          <option key={d.id} value={d.id}>
            {d.name} - {d.specialization}
          </option>
        ))}
      </select>

      <br /><br />

      {/* Patient Dropdown */}
      <select
        value={patientId}
        onChange={(e) => setPatientId(e.target.value)}
      >
        <option value="">Select Patient</option>
        {patients.map((p) => (
          <option key={p.id} value={p.id}>
            {p.name} ({p.age})
          </option>
        ))}
      </select>

      <br /><br />

      {/* Button */}
      <button
        onClick={bookAppointment}
        disabled={loading || !doctorId || !patientId}
      >
        {loading ? "Booking..." : "Book Appointment"}
      </button>
    </div>
  );
}

export default Appointments;