import xgboost as xgb
import pandas as pd
import numpy as np
import warnings

# Suppress warnings
warnings.filterwarnings("ignore")

# Load the new model
model = xgb.XGBRegressor()
model.load_model("Rossmann_regression.json")  # Ensure correct path

# Print feature importances
print("\n🔹 Feature Importances from Model:")
feature_importance = model.feature_importances_
feature_names = [
    "DayOfWeek", "Customers", "Promo", "StateHoliday", "SchoolHoliday", 
    "CompetitionDistance", "Promo2", "StoreType_b", "StoreType_c", 
    "StoreType_d", "Assortment_c", "PromoInterval_Feb_May_Aug_Nov", 
    "PromoInterval_Mar_Jun_Sept_Dec", "Day", "CompetitionDuration"
]
for name, importance in zip(feature_names, feature_importance):
    print(f"{name}: {importance:.4f}")

# Load training data (update path)
TRAIN_DATA_PATH = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\train_cleaned.csv"
df = pd.read_csv(TRAIN_DATA_PATH)

# Check Customers distribution
print("\n🔹 Customers Distribution per DayOfWeek:")
print(df.groupby("DayOfWeek")["Customers"].describe())

# Simple Linear Regression Test on Customers
from sklearn.linear_model import LinearRegression

print("\n🔹 Simple Linear Regression Test on Customers:")
X = df[["Customers"]]
y = df["Sales"]

reg = LinearRegression().fit(X, y)
predicted_sales = reg.predict([[100], [1000], [5000], [10000]])

print(f"Predicted Sales: {predicted_sales}")

# Testing Model Predictions with Different Customers Values
print("\n🔹 Testing Model Predictions with Different Customers Values:")
test_data = {
    "DayOfWeek": 3,
    "Customers": [100, 1000, 5000, 10000],
    "Promo": 0,
    "StateHoliday": 0,
    "SchoolHoliday": 0,
    "CompetitionDistance": 500,
    "Promo2": 0,
    "StoreType_b": 0,
    "StoreType_c": 0,
    "StoreType_d": 0,
    "Assortment_c": 0,
    "PromoInterval_Feb_May_Aug_Nov": 0,
    "PromoInterval_Mar_Jun_Sept_Dec": 0,
    "Day": 15,
    "CompetitionDuration": 12,
}

for customers in test_data["Customers"]:
    input_values = np.array([
        test_data["DayOfWeek"], customers, test_data["Promo"],
        test_data["StateHoliday"], test_data["SchoolHoliday"],
        test_data["CompetitionDistance"], test_data["Promo2"],
        test_data["StoreType_b"], test_data["StoreType_c"], 
        test_data["StoreType_d"], test_data["Assortment_c"], 
        test_data["PromoInterval_Feb_May_Aug_Nov"], 
        test_data["PromoInterval_Mar_Jun_Sept_Dec"], 
        test_data["Day"], test_data["CompetitionDuration"]
    ]).reshape(1, -1)

    predicted = model.predict(input_values)[0]
    print(f"Customers = {customers} → Predicted Sales: {predicted:.2f}")
