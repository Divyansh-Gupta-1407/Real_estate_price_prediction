import pandas as pd
import mysql.connector

# Load the cleaned data
file_path = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\store_cleaned.csv"
df_store = pd.read_csv(file_path)

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akshat@1105",
    database="sales_forecasting"
)
cursor = conn.cursor()

# Insert data row by row
query = """
INSERT INTO stores (Store, StoreType, Assortment, CompetitionDistance, CompetitionOpenSinceMonth, 
                    CompetitionOpenSinceYear, Promo2, Promo2SinceWeek, Promo2SinceYear, PromoInterval)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Convert NaN values to None (NULL in MySQL)
df_store = df_store.where(pd.notnull(df_store), None)

for _, row in df_store.iterrows():
    cursor.execute(query, tuple(row))

# Commit and close connection
conn.commit()
cursor.close()
conn.close()

print("Data inserted successfully!")
