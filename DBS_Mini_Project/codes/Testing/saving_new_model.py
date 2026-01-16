import xgboost as xgb
import pickle

# Load the existing .pkl model
with open("Rossmann_regression.pkl", "rb") as file:
    model = pickle.load(file)

# Save in XGBoost's native format
model.save_model("Rossmann_regression.json")  # or use "Rossmann_regression.bin"

print("Model successfully converted to XGBoost format!")
