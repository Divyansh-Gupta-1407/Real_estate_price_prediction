import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the datasets
original_df = pd.read_csv("C:/Users/Akshat - Personal/Visual Studio Code/DBS_Mini_Project/train_cleaned.csv")
cleaned_df = pd.read_csv("C:/Users/Akshat - Personal/Visual Studio Code/DBS_Mini_Project/train_outliers_handled.csv")

# Create subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Histogram - Before
sns.histplot(original_df["Sales"], bins=50, kde=True, ax=axes[0, 0], color="red")
axes[0, 0].set_title("Sales Distribution (Before Outlier Handling)")

# Histogram - After
sns.histplot(cleaned_df["Sales"], bins=50, kde=True, ax=axes[0, 1], color="green")
axes[0, 1].set_title("Sales Distribution (After Outlier Handling)")

# Boxplot - Before
sns.boxplot(x=original_df["Sales"], ax=axes[1, 0], color="red")
axes[1, 0].set_title("Sales Boxplot (Before Outlier Handling)")

# Boxplot - After
sns.boxplot(x=cleaned_df["Sales"], ax=axes[1, 1], color="green")
axes[1, 1].set_title("Sales Boxplot (After Outlier Handling)")

plt.tight_layout()
plt.show()
