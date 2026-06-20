import sqlite3
import pandas as pd


conn= sqlite3.connect("inventory.db")
tables = pd.read_sql_query("select name from sqlite_master WHERE type = 'table'",conn)

for table in tables['name']:
    print("Tabel name",table)
    df = pd.read_sql_query(f"select * from {table} limit 5",conn)
    print(df)

