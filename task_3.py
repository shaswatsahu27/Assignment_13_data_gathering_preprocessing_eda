# Task 3: Load Data from SQL Database
import sqlite3
import pandas as pd

conn = sqlite3.connect("sample.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary REAL
)
""")

rows = [
    (1, "Amit", "Sales", 50000),
    (2, "Neha", "HR", 55000),
    (3, "Rahul", "IT", 70000),
    (4, "Sneha", "IT", 72000),
    (5, "Pooja", "Finance", 65000),
]

cursor.executemany(
    "INSERT OR REPLACE INTO employees (id, name, department, salary) VALUES (?, ?, ?, ?)",
    rows,
)
conn.commit()

df_sql = pd.read_sql_query("SELECT * FROM employees", conn)
print(df_sql)

conn.close()