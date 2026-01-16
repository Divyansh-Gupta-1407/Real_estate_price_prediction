import pickle
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# 🔹 Load your trained model
MODEL_PATH = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\Rossmann_regression.pkl"
model = pickle.load(open(MODEL_PATH, "rb"))

# 🔹 Feature names (update if different)
features = [
    "DayOfWeek", "Customers", "Promo", "StateHoliday", "SchoolHoliday",
    "CompetitionDistance", "Promo2", "StoreType_b", "StoreType_c", "StoreType_d",
    "Assortment_c", "PromoInterval_Feb_May_Aug_Nov", "PromoInterval_Mar_Jun_Sept_Dec",
    "Day", "CompetitionDuration"
]

# 🔹 Print feature importances if available
if hasattr(model, "feature_importances_"):
    print("\n🔹 Feature Importances from Model:")
    for feature, importance in zip(features, model.feature_importances_):
        print(f"{feature}: {importance:.4f}")
else:
    print("\n⚠️ Model does not support feature importance extraction.")

# 🔹 Load training data (update path if needed)
TRAIN_DATA_PATH = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\train_cleaned.csv"

try:
    df = pd.read_csv(TRAIN_DATA_PATH)

    # 🔹 Check Customers distribution per DayOfWeek
    print("\n🔹 Customers Distribution per DayOfWeek:")
    print(df.groupby("DayOfWeek")["Customers"].describe())

    # 🔹 Train a simple Linear Regression model to check if Customers affects Sales
    X_train = df[["Customers"]]
    y_train = df["Sales"]
    lin_reg = LinearRegression()
    lin_reg.fit(X_train, y_train)

    print("\n🔹 Simple Linear Regression Test on Customers:")
    test_customers = np.array([[500], [1000], [5000], [10000]])
    print(f"Predicted Sales: {lin_reg.predict(test_customers)}")

except Exception as e:
    print("\n⚠️ Could not load training data:", str(e))

# 🔹 Test the model with varying Customers values
print("\n🔹 Testing Model Predictions with Different Customers Values:")
test_cases = [
    [3, 100, 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 15, 12],  # Base case
    [3, 1000, 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 15, 12],  # 10x Customers
    [3, 5000, 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 15, 12],  # 50x Customers
    [3, 10000, 0, 0, 0, 500, 0, 0, 0, 0, 0, 0, 0, 15, 12],  # 100x Customers
]

for case in test_cases:
    prediction = model.predict(np.array(case).reshape(1, -1))
    print(f"Customers = {case[1]} ➡ Predicted Sales: {prediction[0]:.2f}")
