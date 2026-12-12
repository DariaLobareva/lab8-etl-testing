"""Смотрим что лежит в базе после ETL"""
import sqlite3

import pandas as pd

conn = sqlite3.connect('employees.db')
df = pd.read_sql('SELECT * FROM employees', conn)
conn.close()
print(df.to_string(index=False))
print(f"\nВсего записей в таблице employees: {len(df)}")
