import mysql.connector
import pandas as pd

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",  # Change if needed
    user="root",
    password="Akshat@1105",
    database="sales_forecasting"
)

# Query test data
query = "SELECT * FROM test_data;"
df_test = pd.read_sql(query, conn)

# Close connection
conn.close()

# Check if data is loaded correctly
print(df_test.head())
