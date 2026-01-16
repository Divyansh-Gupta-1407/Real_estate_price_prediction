from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import pandas as pd
import pickle
import numpy as np

# app = Flask(__name__)
# CORS(app)  # Enable CORS for frontend requests

# # Load trained model
# MODEL_PATH = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\Rossmann_regression.pkl"
# model = joblib.load(MODEL_PATH)

# # Connect to MySQL
# def get_db_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="Akshat@1105",
#         database="sales_forecasting"
#     )

# @app.route("/")
# def home():
#     return "Welcome to the Rossmann Sales Prediction API!"

# # API to fetch stored data
# @app.route("/stores", methods=["GET"])
# def get_stores():
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("SELECT * FROM rossmann_sales")
#     stores = cursor.fetchall()
#     conn.close()
#     return jsonify(stores)

# # API to predict sales based on user input
# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.json  # Get JSON data from frontend

#     # Convert JSON to DataFrame for model input
#     input_df = pd.DataFrame([data])

#     # Make prediction
#     predicted_sales = model.predict(input_df)[0]
    
#     return jsonify({"predicted_sales": predicted_sales})

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, jsonify
import mysql.connector
from flask_cors import CORS


app = Flask(__name__)
CORS(app)


# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akshat@1105",
        database="sales_forecasting"
    )

# API to fetch store data
@app.route('/api/stores', methods=['GET'])
def get_stores():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT Store, StoreType, Assortment, CompetitionDistance FROM stores")
    stores = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(stores)

@app.route('/api/stores/<int:store_id>', methods=['GET'])
def get_store_details(store_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch detailed store info for the given store_id
    cursor.execute("""
        SELECT * FROM stores WHERE Store = %s
    """, (store_id,))

    store_details = cursor.fetchone()

    cursor.close()
    conn.close()

    if store_details:
        return jsonify(store_details)
    else:
        return jsonify({"error": "Store not found"}), 404


@app.route("/api/sales")
def get_sales():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Get parameters from frontend
        page = int(request.args.get("page", 1))
        rows_per_page = int(request.args.get("rowsPerPage", 10))
        offset = (page - 1) * rows_per_page

        group_by = request.args.get("groupBy", None)
        start_date = request.args.get("startDate", None)
        end_date = request.args.get("endDate", None)
        is_open = request.args.get("open", None)
        store = request.args.get("store", None)  # Store search

        params = []

        if store:
            # If store is searched, group by DayOfWeek
            query = """
                SELECT DayOfWeek, AVG(Sales) AS AvgSales, AVG(Customers) AS AvgCustomers, COUNT(*) AS TotalEntries
                FROM sales
                WHERE Store = %s
            """
            params.append(store)
        else:
            # Base Query
            query = "SELECT Store, Date, Sales, Customers FROM sales WHERE 1=1"

        # Apply Date Range Filter
        if start_date and end_date:
            query += " AND Date BETWEEN %s AND %s"
            params.extend([start_date, end_date])

        # Apply Open Filter
        if is_open is not None:
            query += " AND Open = %s"
            params.append(is_open)

        # Apply Grouping
        if store:
            query += " GROUP BY DayOfWeek ORDER BY DayOfWeek"
        elif group_by:
            query = f"""
                SELECT {group_by}, AVG(Sales) AS AvgSales, AVG(Customers) AS AvgCustomers, COUNT(*) AS TotalEntries 
                FROM sales WHERE 1=1
            """
            if start_date and end_date:
                query += " AND Date BETWEEN %s AND %s"
            if is_open is not None:
                query += " AND Open = %s"
            query += f" GROUP BY {group_by} LIMIT {rows_per_page} OFFSET {offset}"
        else:
            query += " LIMIT %s OFFSET %s"
            params.extend([rows_per_page, offset])

        cursor.execute(query, params)
        sales_data = cursor.fetchall()

        # Get total pages
        cursor.execute("SELECT COUNT(*) AS total FROM sales")
        total_rows = cursor.fetchone()["total"]
        total_pages = (total_rows + rows_per_page - 1) // rows_per_page

        return jsonify({"sales": sales_data, "totalPages": total_pages})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

# Load the model
MODEL_PATH = "C:\\Users\\Akshat - Personal\\Visual Studio Code\\DBS_Mini_Project\\Rossmann_regression.pkl"
model = pickle.load(open(MODEL_PATH, "rb"))

@app.route("/api/predict", methods=["POST"])
def predict_sales():
    try:
        data = request.json  
        print("Received data:", data)  # Debugging

        required_features = [
            "DayOfWeek", "Customers", "Promo", "StateHoliday", "SchoolHoliday",
            "CompetitionDistance", "Promo2", "StoreType_b", "StoreType_c", "StoreType_d",
            "Assortment_c", "PromoInterval_Feb_May_Aug_Nov", "PromoInterval_Mar_Jun_Sept_Dec",
            "Day", "CompetitionDuration"
        ]

        # Extract and process input values
        input_values = [data.get(feature, 0) for feature in required_features]
        print("Processed input values:", input_values)  # Debugging

        input_array = np.array(input_values).reshape(1, -1)

        # Ensure the model is making a different prediction each time
        predicted_sales = model.predict(input_array)
        print("Predicted sales:", predicted_sales[0])  # Debugging

        return jsonify({"predicted_sales": float(predicted_sales[0])})

    except Exception as e:
        print("Error:", str(e))  # Debugging
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)


if __name__ == '__main__':
    app.run(debug=True)

