import React, { useEffect, useState } from "react";
import API from "../api/api";

function Doctors() {
  const [doctors, setDoctors] = useState([]);

  useEffect(() => {
    API.get("/doctors")
      .then((res) => setDoctors(res.data))
      .catch((err) => console.log(err));
  }, []);

  return (
    <div>
      <h2>Doctors</h2>
      {doctors.map((doc) => (
        <div key={doc.id}>
          <p>{doc.name} - {doc.specialization}</p>
        </div>
      ))}
    </div>
  );
}

export default Doctors;