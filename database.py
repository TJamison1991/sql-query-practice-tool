import sqlite3
import os

## set path for created db
DB_PATH = os.path.join(os.path.dirname(__file__), "data", "practice.db")

## function to create the three necessary tables
def create_tables():
    connection = sqlite3.connect(DB_PATH)

    ## connect to db
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers(
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                city TEXT,
                joined_date TEXT
        )"""
    )

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                price FLOAT NOT NULL
        )"""
    )

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders(
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                order_date TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
        )"""
    )

    connection.commit()
    connection.close()
    print("Tables created successfully!")

## call function
if __name__ == "__main__":
    create_tables()