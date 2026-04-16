import pandas as pd
import sqlite3
import os

## set path for db
DB_PATH = os.path.join(os.path.dirname(__file__), "data", "practice.db")

## function for running queries
def run_query(query):
    conn=sqlite3.connect(DB_PATH)

    if not query.upper().startswith("SELECT"):
        print("Warning! Only SELECT statements allowed.")
        conn.close()
        return
    else:
        df = pd.read_sql_query(query,conn)
    conn.close()
    print("Query ran successfully.")
    print(df)

## call function
if __name__ == "__main__":
    run_query("SELECT * FROM customers")