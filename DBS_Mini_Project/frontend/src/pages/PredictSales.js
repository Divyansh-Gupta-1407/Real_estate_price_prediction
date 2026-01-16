import React, { useState } from "react";
import "./PredictSales.css"; // CSS file for styling

const PredictSales = () => {
  const [formData, setFormData] = useState({
    DayOfWeek: 1,
    Customers: 100,
    Promo: 0,
    StateHoliday: 0,
    SchoolHoliday: 0,
    CompetitionDistance: 500,
    Promo2: 0,
    StoreType_b: 0,
    StoreType_c: 0,
    StoreType_d: 0,
    Assortment_c: 0,
    PromoInterval_Feb_May_Aug_Nov: 0,
    PromoInterval_Mar_Jun_Sept_Dec: 0,
    Day: 15,
    CompetitionDuration: 12,
  });

  const [predictedSales, setPredictedSales] = useState(null);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    const updatedValue = Number(value);
    setFormData((prevData) => {
      const newData = { ...prevData, [name]: updatedValue };
      console.log("Updated formData:", newData); // Debugging
      return newData;
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);

    console.log("Sending data to API:", formData); // Debugging

    try {
      const response = await fetch("http://localhost:5000/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      });

      const data = await response.json();
      console.log("Received response:", data); // Debugging

      if (response.ok) {
        setPredictedSales(data.predicted_sales);
      } else {
        setError(data.error || "Error predicting sales");
      }
    } catch (err) {
      setError("Failed to connect to server");
    }
  };

  return (
    <div className="predict-sales-container">
      <h2>Predict Sales</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Day of the Week:</label>
          <input type="number" name="DayOfWeek" value={formData.DayOfWeek} onChange={handleChange} required />
        </div>

        <div className="form-group">
          <label>Customers:</label>
          <input type="number" name="Customers" value={formData.Customers} onChange={handleChange} required />
        </div>

        <div className="form-group">
          <label>Promo (0/1):</label>
          <select name="Promo" value={formData.Promo} onChange={handleChange}>
            <option value={0}>No</option>
            <option value={1}>Yes</option>
          </select>
        </div>

        <div className="form-group">
          <label>State Holiday (0/1):</label>
          <select name="StateHoliday" value={formData.StateHoliday} onChange={handleChange}>
            <option value={0}>No</option>
            <option value={1}>Yes</option>
          </select>
        </div>

        <div className="form-group">
          <label>School Holiday (0/1):</label>
          <select name="SchoolHoliday" value={formData.SchoolHoliday} onChange={handleChange}>
            <option value={0}>No</option>
            <option value={1}>Yes</option>
          </select>
        </div>

        <div className="form-group">
          <label>Competition Distance:</label>
          <input type="number" name="CompetitionDistance" value={formData.CompetitionDistance} onChange={handleChange} required />
        </div>

        <div className="form-group">
          <label>Promo2 (0/1):</label>
          <select name="Promo2" value={formData.Promo2} onChange={handleChange}>
            <option value={0}>No</option>
            <option value={1}>Yes</option>
          </select>
        </div>

        <div className="form-group">
          <label>Day:</label>
          <input type="number" name="Day" value={formData.Day} onChange={handleChange} required />
        </div>

        <div className="form-group">
          <label>Competition Duration (months):</label>
          <input type="number" name="CompetitionDuration" value={formData.CompetitionDuration} onChange={handleChange} required />
        </div>

        <button type="submit">Predict Sales</button>
      </form>

      {predictedSales !== null && (
        <div className="result">
          <h3>Predicted Sales: {Math.round(predictedSales)}</h3>
        </div>
      )}

      {error && <p className="error">Error: {error}</p>}
    </div>
  );
};

export default PredictSales;
