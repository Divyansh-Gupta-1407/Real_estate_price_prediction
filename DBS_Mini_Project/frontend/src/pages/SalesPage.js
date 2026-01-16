import React, { useState, useEffect } from "react";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar, Legend
} from "recharts";
import "./SalesPage.css";

const SalesPage = () => {
  const [sales, setSales] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [groupBy, setGroupBy] = useState("");
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [storeSearch, setStoreSearch] = useState("");

  useEffect(() => {
    setLoading(true);
    let url = `http://localhost:5000/api/sales`;

    if (groupBy) url += `?groupBy=${groupBy}`;
    if (startDate && endDate) url += `&startDate=${startDate}&endDate=${endDate}`;
    if (storeSearch) url += `&store=${storeSearch}`;

    fetch(url)
      .then((response) => response.json())
      .then((data) => {
        setSales(data.sales);
        setLoading(false);
      })
      .catch((error) => {
        setError(error.message);
        setLoading(false);
      });
  }, [groupBy, startDate, endDate, storeSearch]);

  return (
    <div className="sales-container">
      <h2>Sales Data Analysis</h2>

      {/* Filters */}
      <div className="filters">
        <label>
          Group By:
          <select value={groupBy} onChange={(e) => setGroupBy(e.target.value)}>
            <option value="">None</option>
            <option value="Store">Store</option>
            <option value="DayOfWeek">Day of the Week</option>
          </select>
        </label>

        <label>
          Start Date:
          <input type="date" value={startDate} onChange={(e) => setStartDate(e.target.value)} />
        </label>

        <label>
          End Date:
          <input type="date" value={endDate} onChange={(e) => setEndDate(e.target.value)} />
        </label>

        <label>
          Search Store:
          <input type="number" placeholder="Enter store number..." value={storeSearch} onChange={(e) => setStoreSearch(e.target.value)} />
        </label>
      </div>

      {loading && <p>Loading...</p>}
      {error && <p>Error: {error}</p>}

      {!loading && !error && sales.length > 0 && (
        <div className="charts-container">
          {/* Line Chart for Sales Trends */}
          <h3>Sales Trends</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={sales}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey={groupBy || "Store"} />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="AvgSales" stroke="#8884d8" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>

          {/* Bar Chart for Sales Comparison */}
          <h3>Sales Comparison</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={sales}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey={groupBy || "Store"} />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="AvgSales" fill="#82ca9d" />
              <Bar dataKey="AvgCustomers" fill="#8884d8" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
};

export default SalesPage;
