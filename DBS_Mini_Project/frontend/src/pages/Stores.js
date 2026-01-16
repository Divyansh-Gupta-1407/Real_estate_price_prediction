import React, { useState, useEffect } from "react";
import "./Stores.css"; // Import the external CSS file

function Stores() {
  const [stores, setStores] = useState([]);
  const [selectedStore, setSelectedStore] = useState(null);
  const [search, setSearch] = useState("");
  const [filterType, setFilterType] = useState("All");
  const [currentPage, setCurrentPage] = useState(1);
  const storesPerPage = 10;

  useEffect(() => {
    fetch("http://127.0.0.1:5000/api/stores")
      .then((response) => response.json())
      .then((data) => setStores(data))
      .catch((error) => console.error("Error fetching stores:", error));
  }, []);

  const filteredStores = stores.filter(
    (store) =>
      store.Store.toString().includes(search) &&
      (filterType === "All" || store.StoreType === filterType)
  );

  const indexOfLastStore = currentPage * storesPerPage;
  const indexOfFirstStore = indexOfLastStore - storesPerPage;
  const currentStores = filteredStores.slice(indexOfFirstStore, indexOfLastStore);
  const totalPages = Math.ceil(filteredStores.length / storesPerPage);

  const fetchStoreDetails = (storeId) => {
    fetch(`http://127.0.0.1:5000/api/stores/${storeId}`)
      .then((response) => response.json())
      .then((data) => setSelectedStore(data))
      .catch((error) => console.error("Error fetching store details:", error));
  };

  return (
    <div className="stores-container">
      <h1>Stores Information</h1>

      <div className="search-filter">
        <input
          type="text"
          placeholder="Search by Store ID..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />

        <select value={filterType} onChange={(e) => setFilterType(e.target.value)}>
          <option value="All">All Store Types</option>
          <option value="a">Type A</option>
          <option value="b">Type B</option>
          <option value="c">Type C</option>
          <option value="d">Type D</option>
        </select>
      </div>

      <table className="store-table">
        <thead>
          <tr>
            <th>Store</th>
            <th>Type</th>
            <th>Assortment</th>
            <th>Competition Distance</th>
          </tr>
        </thead>
        <tbody>
          {currentStores.map((store) => (
            <tr key={store.Store} onClick={() => fetchStoreDetails(store.Store)}>
              <td>{store.Store}</td>
              <td>{store.StoreType}</td>
              <td>{store.Assortment}</td>
              <td>{store.CompetitionDistance}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <div className="store-pagination">
        <button onClick={() => setCurrentPage((prev) => Math.max(prev - 1, 1))} disabled={currentPage === 1}>
          Previous
        </button>

        <span>Page {currentPage} of {totalPages}</span>

        <button onClick={() => setCurrentPage((prev) => Math.min(prev + 1, totalPages))} disabled={currentPage === totalPages}>
          Next
        </button>
      </div>

      {selectedStore && (
        <div className="modal-overlay">
          <div className="modal-content">
            <h2>Store {selectedStore.Store} Details</h2>
            <p><strong>Store Type:</strong> {selectedStore.StoreType}</p>
            <p><strong>Assortment:</strong> {selectedStore.Assortment}</p>
            <p><strong>Competition Distance:</strong> {selectedStore.CompetitionDistance}</p>
            <p><strong>Competition Open Since:</strong> {selectedStore.CompetitionOpenSinceYear}</p>
            <p><strong>Promo2 Active:</strong> {selectedStore.Promo2 ? "Yes" : "No"}</p>

            <button onClick={() => setSelectedStore(null)}>Close</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default Stores;
