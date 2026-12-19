
import pandas as pd
import sqlite3
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# Create database folder
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/shopping_analysis.db")

# Store dataset in SQLite table
df.to_sql(
    "shopping_customers",
    connection,
    if_exists="replace",
    index=False
)

print("DATABASE CREATED SUCCESSFULLY")

# Check total records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM shopping_customers")
print("Total Records:", cursor.fetchone()[0])

connection.close()

print("Database saved: database/shopping_analysis.db")
