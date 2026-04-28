import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import Doctors from "./pages/Doctors";
import Patients from "./pages/Patients";
import Appointments from "./pages/Appointments";
import Login from "./pages/Login";

function App() {
  return (
    <BrowserRouter>
      <div style={{ padding: "20px" }}>
        <h1>Hospital App 🚀</h1>

        {/* ✅ Navbar */}
        <nav style={{ marginBottom: "20px" }}>
          <Link to="/" style={{ marginRight: "10px" }}>Home</Link>
          <Link to="/doctors" style={{ marginRight: "10px" }}>Doctors</Link>
          <Link to="/patients" style={{ marginRight: "10px" }}>Patients</Link>
          <Link to="/appointments">Appointments</Link>
        </nav>

        <Routes>
          <Route path="/" element={<h2>Welcome! Select a page 👇</h2>} />
          <Route path="/doctors" element={<Doctors />} />
          <Route path="/patients" element={<Patients />} />
          <Route path="/appointments" element={<Appointments />} />
        <Route path="/login" element={<Login />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;