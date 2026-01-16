import pandas as pd
import mysql.connector

# Load the cleaned train data
df_sales = pd.read_csv(r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\train_cleaned.csv")

# Convert 'Date' column to proper format
df_sales['Date'] = pd.to_datetime(df_sales['Date']).dt.strftime('%Y-%m-%d')

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akshat@1105",
    database="sales_forecasting"
)
cursor = conn.cursor()

# SQL query to insert data
sql = """
INSERT INTO sales2 (Store, DayOfWeek, Date, Sales, Customers, Open, Promo, StateHoliday, SchoolHoliday) 
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Convert dataframe to list of tuples for fast insertion
data = df_sales.values.tolist()

# Bulk insert
cursor.executemany(sql, data)

# Commit and close
conn.commit()
cursor.close()
conn.close()

print(f"{len(df_sales)} rows inserted into MySQL.")
