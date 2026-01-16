import pandas as pd
import tensorflow as tf
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Load the extracted data
file_path = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\test_cleaned.csv"
df_test = pd.read_csv(file_path)

# Display the first few rows
print(df_test.head())

# Check data types and missing values
print(df_test.info())
print(df_test.isnull().sum())

if df_test["StateHoliday"].dtype == "object":
    encoder = LabelEncoder()
    df_test["StateHoliday"] = encoder.fit_transform(df_test["StateHoliday"])

# Load the trained model
model_path = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\model.keras"
model = tf.keras.models.load_model(model_path)
X_test = df_test.drop(columns=["Id"], errors="ignore").values

# Make predictions
predictions = model.predict(X_test)

# Attach predictions to the original DataFrame
df_test["Predicted_Sales"] = predictions

# Save results
df_test.to_csv("test_with_predictions.csv", index=False)
print("Predictions saved successfully!")
