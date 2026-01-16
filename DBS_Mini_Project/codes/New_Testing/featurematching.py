import json
import xgboost as xgb
import pandas as pd
import numpy as np

# Load JSON model
print("\n📥 Loading JSON Model...")
model = xgb.XGBRegressor()
model.load_model("Rossmann_regression.json")
print("✅ JSON Model Loaded Successfully!")

# Load training data to extract actual sales and feature names
print("\n📥 Loading Training Data...")
train_data = pd.read_csv("final_dataframe.csv")  # Update with your actual file
train_features = train_data.columns.tolist()
print("✅ Training Data Loaded Successfully!")
print(f"📌 Feature Names from Training Data: {train_features}\n")

# Prepare test inputs (Modify values to test different cases)
test_inputs = pd.DataFrame([
    {'DayOfWeek': 5, 'Customers': 100, 'Promo': 1, 'StateHoliday': 0, 'SchoolHoliday': 0,
     'CompetitionDistance': 500, 'Promo2': 1, 'StoreType_b': 0, 'StoreType_c': 1,
     'StoreType_d': 0, 'Assortment_c': 1, 'PromoInterval_Feb,May,Aug,Nov': 0,
     'PromoInterval_Mar,Jun,Sept,Dec': 1, 'Day': 15, 'CompetitionDuration': 100}
])

# Ensure test input matches training feature order
test_inputs = test_inputs[train_features[:-1]]  # Exclude 'Sales' column

print("\n📝 Prepared Test Inputs:")
print(test_inputs)

# Make predictions
print("\n🎯 Making Predictions...")
predicted_sales = model.predict(test_inputs)
print(f"✅ Predicted Sales: {predicted_sales[0]:.2f}\n")

# Compare with actual sales (Taking a random row from training data)
actual_sales = train_data.iloc[0]['Sales']
print(f"📊 Actual Sales from Dataset: {actual_sales:.2f}")
print(f"📊 Difference: {abs(predicted_sales[0] - actual_sales):.2f}\n")

# Feature Importance Analysis
print("\n📊 Feature Importance Analysis...")
feature_importance = model.get_booster().get_score(importance_type='weight')
sorted_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)

if sorted_features:
    print("🔢 Top 5 Important Features:")
    for feature, score in sorted_features[:5]:
        print(f"   {feature}: {score}")
else:
    print("❌ No feature importance found in model.")

print("\n✅ All Tests Completed Successfully!")
