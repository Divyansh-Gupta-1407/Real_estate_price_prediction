import React from "react";
import "./Home.css";

const Home = () => {
  return (
    <div className="home-container">
      <div className="hero-section">
        <h1>Welcome to Rossmann Sales Dashboard</h1>
        <p>Analyze and predict store sales with interactive data insights.</p>
      </div>

      <div className="features-section">
        <div className="feature-card">
          <h2>📊 Sales Analysis</h2>
          <p>Explore historical sales data with filtering and grouping options.</p>
        </div>

        <div className="feature-card">
          <h2>🏪 Store Insights</h2>
          <p>Compare stores based on sales trends, customers, and promotions.</p>
        </div>

        <div className="feature-card">
          <h2>🤖 Predict Future Sales</h2>
          <p>Use machine learning to forecast store sales based on key parameters.</p>
        </div>
      </div>
    </div>
  );
};

export default Home;
