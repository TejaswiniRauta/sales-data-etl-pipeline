import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect('sales.db')

# Query to fetch data from the 'sales' table
query = "SELECT * FROM sales"

# Load the data into a DataFrame
df = pd.read_sql(query, conn)

# Close the connection
conn.close()

# Print the DataFrame
print(df.head())  # Show first 5 rows
