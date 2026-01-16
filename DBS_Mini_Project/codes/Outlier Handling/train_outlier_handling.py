import pandas as pd
import numpy as np

# Load the train dataset
train_df = pd.read_csv("C:/Users/Akshat - Personal/Visual Studio Code/DBS_Mini_Project/train_cleaned.csv")

# Calculate IQR for Sales
Q1 = train_df["Sales"].quantile(0.25)
Q3 = train_df["Sales"].quantile(0.75)
IQR = Q3 - Q1

# Define the outlier bounds
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Define capping limits
lower_cap = train_df["Sales"].quantile(0.01)  # 1st percentile
upper_cap = train_df["Sales"].quantile(0.99)  # 99th percentile

# Replace outliers with capping values
train_df["Sales"] = np.where(train_df["Sales"] > upper_bound, upper_cap, train_df["Sales"])
train_df["Sales"] = np.where(train_df["Sales"] < lower_bound, lower_cap, train_df["Sales"])

# Optional: Log Transformation
train_df["Log_Sales"] = np.log1p(train_df["Sales"])  # log1p to avoid log(0) errors

# Save the cleaned dataset
train_df.to_csv("C:/Users/Akshat - Personal/Visual Studio Code/DBS_Mini_Project/train_outliers_handled.csv", index=False)

print("Outliers handled and saved successfully.")
