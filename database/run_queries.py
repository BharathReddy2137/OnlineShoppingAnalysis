
import sqlite3

# Connect to database
connection = sqlite3.connect("database/shopping_analysis.db")

cursor = connection.cursor()

print("\n========== SQL ANALYSIS RESULTS ==========\n")

# Query 1: Total customers
cursor.execute("""
SELECT COUNT(*)
FROM shopping_customers
""")
print("1. Total Customers:", cursor.fetchone()[0])


# Query 2: Total purchases
cursor.execute("""
SELECT COUNT(*)
FROM shopping_customers
WHERE Revenue = 1
""")
print("2. Total Purchases:", cursor.fetchone()[0])


# Query 3: Visitor type distribution
cursor.execute("""
SELECT
    CASE
        WHEN VisitorType_Returning_Visitor = 1
        THEN 'Returning Visitor'
        ELSE 'Other Visitors'
    END,
    COUNT(*)
FROM shopping_customers
GROUP BY VisitorType_Returning_Visitor
""")
print("\n3. Visitor Type Distribution:")
for row in cursor.fetchall():
    print(row)


# Query 4: Monthly visitor distribution
cursor.execute("""
SELECT
    SUM(Month_Dec) AS December,
    SUM(Month_Feb) AS February,
    SUM(Month_Mar) AS March,
    SUM(Month_May) AS May,
    SUM(Month_June) AS June,
    SUM(Month_Nov) AS November
FROM shopping_customers
""")
print("\n4. Monthly Visitor Distribution:")
print(cursor.fetchone())


# Query 5: Average page value
cursor.execute("""
SELECT ROUND(AVG(PageValues), 2)
FROM shopping_customers
""")
print("\n5. Average Page Value:", cursor.fetchone()[0])


connection.close()

print("\n========== ALL 5 QUERIES EXECUTED ==========")
