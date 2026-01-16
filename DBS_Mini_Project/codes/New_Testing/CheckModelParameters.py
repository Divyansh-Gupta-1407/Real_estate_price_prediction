import pandas as pd

# Path to Training CSV
TRAIN_CSV_PATH = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\final_dataframe.csv"  # Update with the actual path

def inspect_training_data(csv_path):
    """Load the training CSV and display column names."""
    try:
        df = pd.read_csv(csv_path, nrows=5)  # Load only first few rows
        print("\n✅ Training Data Loaded Successfully!")
        print("\n📊 Feature Names from Training Data:\n", df.columns.tolist())

    except Exception as e:
        print(f"\n❌ Error loading Training Data: {e}")

# Run Feature Extraction
inspect_training_data(TRAIN_CSV_PATH)
