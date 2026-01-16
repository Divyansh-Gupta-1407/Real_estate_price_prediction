import React from "react";
import { BrowserRouter as Router, Route, Routes, Link } from "react-router-dom";
import Home from "./pages/Home";
import Stores from "./pages/Stores";
import SalesPage from "./pages/SalesPage";
import PredictSales from "./pages/PredictSales";
import "./App.css"; // Link to the CSS file

function App() {
  return (
    <Router>
      <div>
        <nav className="navbar">
          <ul className="nav-list">
            <li><Link to="/">Home</Link></li>
            <li><Link to="/stores">Stores</Link></li>
            <li><Link to="/sales">Sales</Link></li>
            <li><Link to="/predict">Predict</Link></li>
          </ul>
        </nav>

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/stores" element={<Stores />} />
          <Route path="/sales" element={<SalesPage />} />
          <Route path="/predict" element={<PredictSales />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
