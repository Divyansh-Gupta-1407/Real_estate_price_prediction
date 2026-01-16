# Load the model (Pick one format: .pkl or .joblib)
# MODEL_PATH = "C:\\Users\\Akshat - Personal\\Visual Studio Code\\DBS_Mini_Project\\Rossmann_regression.pkl"
# model = pickle.load(open(MODEL_PATH, "rb"))

# @app.route("/api/predict", methods=["POST"])
# def predict_sales():
#     try:
#         data = request.json  # Receive JSON input

#         # Convert input data to the correct format for the model
#         required_features = [
#             "DayOfWeek", "Customers", "Promo", "StateHoliday", "SchoolHoliday",
#             "CompetitionDistance", "Promo2", "StoreType_b", "StoreType_c", "StoreType_d",
#             "Assortment_c", "PromoInterval_Feb_May_Aug_Nov", "PromoInterval_Mar_Jun_Sept_Dec",
#             "Day", "CompetitionDuration"
#         ]

#         # Extract values from JSON, ensuring missing values are handled
#         input_values = [data.get(feature, 0) for feature in required_features]
        
#         # Convert to NumPy array and reshape for model input
#         input_array = np.array(input_values).reshape(1, -1)

#         # Make prediction
#         predicted_sales = model.predict(input_array)

#         return jsonify({"predicted_sales": predicted_sales[0]})

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500