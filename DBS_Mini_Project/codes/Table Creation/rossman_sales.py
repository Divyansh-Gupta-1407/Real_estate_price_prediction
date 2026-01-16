import pandas as pd
import mysql.connector

# Load the cleaned data
file_path = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\final_dataframe.csv"
df_store = pd.read_csv(file_path)

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akshat@1105",  # Consider using environment variables for security
    database="sales_forecasting"
)
cursor = conn.cursor()

print("Started to insert into the table")

# Define the SQL query for inserting data
query = """
INSERT INTO rossmann_sales (DayOfWeek, Customers, Promo, StateHoliday, SchoolHoliday, 
                    CompetitionDistance, Promo2, StoreType_b, StoreType_c, StoreType_d, 
                    Assortment_c, PromoInterval_Feb_May_Aug_Nov, PromoInterval_Mar_Jun_Sept_Dec, 
                    Day, CompetitionDuration, Sales)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Insert data row by row
for _, row in df_store.iterrows():
    cursor.execute(query, tuple(row))

# Commit and close connection
conn.commit()
cursor.close()
conn.close()

print("Data inserted successfully!")
