import pandas as pd

# Load the datasets
store_df = pd.read_csv("store.csv")
train_df = pd.read_csv("train.csv")
test_df = pd.read_csv("test.csv")

# Display basic information about each dataset
print("Store Dataset:")
print(store_df.info(), "\n")

print("Train Dataset:")
print(train_df.info(), "\n")

print("Test Dataset:")
print(test_df.info(), "\n")

# Preview the first few rows
print("Store Data Sample:\n", store_df.head(), "\n")
print("Train Data Sample:\n", train_df.head(), "\n")
print("Test Data Sample:\n", test_df.head(), "\n")
