import pandas as pd
import mysql.connector

# Load the cleaned test data
df_test = pd.read_csv(r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\test_cleaned.csv")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",  
    password="Akshat@1105", 
    database="sales_forecasting"
)
cursor = conn.cursor()

# Prepare the SQL query
insert_query = """
INSERT INTO test_data (Id, Store, DayOfWeek, Date, Open, Promo, StateHoliday, SchoolHoliday)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

# Convert 'Date' column to datetime format
df_test['Date'] = pd.to_datetime(df_test['Date'])

# Insert data row by row
data = [tuple(row) for row in df_test.itertuples(index=False, name=None)]
cursor.executemany(insert_query, data)

# Commit the transaction
conn.commit()

# Check row count
cursor.execute("SELECT COUNT(*) FROM test_data")
print("Total rows inserted:", cursor.fetchone()[0])

# Close the connection
cursor.close()
conn.close()
