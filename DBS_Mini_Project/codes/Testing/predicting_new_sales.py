import xgboost as xgb

# Load the model correctly
model = xgb.XGBRegressor()
model.load_model("Rossmann_regression.json")  # Use the new format!

# Test prediction (replace with actual input format)
sample_input = [[1, 100, 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 15, 12]]
predicted_sales = model.predict(sample_input)

print("Predicted Sales:", predicted_sales)
