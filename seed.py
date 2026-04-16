import pandas as pd
import sqlite3
import os

## set path for created DB
DB_PATH = os.path.join(os.path.dirname(__file__), "data", "practice.db")

## load sample data from csv into a dataframe
def seed_data():
    conn = sqlite3.connect(DB_PATH)

    ## import csvs as dataframes
    customers_df = pd.read_csv("sample_data/customers.csv")
    products_df = pd.read_csv("sample_data/products.csv")
    orders_df = pd.read_csv("sample_data/orders.csv")

    ## load dataframes into respective tables in sqlite3
    customers_df.to_sql("customers", con=conn, if_exists="replace", index=False)
    products_df.to_sql("products", con=conn, if_exists="replace", index=False)
    orders_df.to_sql("orders", con=conn, if_exists="replace", index=False)

    ## successful print message
    print("customers loaded successfully.")
    print("products loaded successfully.")
    print("orders loaded successfully.")

## call function
if __name__ == "__main__":
    seed_data()


