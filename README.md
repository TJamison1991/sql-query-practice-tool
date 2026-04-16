# SQL QUERY PRACTICE TOOL

This project is meant to act as a query tool for writing SELECT queries only. This project contains three challenge questions that help teach the user how to run basic queries.

## Features
- Contains a menu system
- Custom query runner
- Security blocking non-SELECT queries
- Results displayed as formatted tables

## Project Structure
```
sql-query-practice-tool/
├── app.py
├── database.py
├── seed.py
├── query_runner.py
├── challenges.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── practice.db
└── sample_data/
    ├── customers.csv
    ├── products.csv
    └── orders.csv
```
## How To Install And Run
- Clone the repo from GitHub
    git clone <repository-url>
- Navigate to sql-query-practice-tool
- Install dependencies
    pip install -r requirements.txt
- Set up the database
    python database.py
- Seed the data
    python seed.py
- Run the app
    python app.py

## Technologies Used
- Python 3
- SQLite - database storage
- pandas - data loading and display

## What I Learned
I learned how to set up securities to ensure only SELECT queries are allowed. I'm also learning to write better README documents. I used this project to strengthen my knowledge of while loops. Throughout this project, I also learned how to better set up a repo structure to help myself remain organized. When creating the databases specifically, I learned how to set up FOREIGN KEYS. If I continued on with this, I would have added more challenges and logic so that if the user got the question wrong, they could choose to try again or continue on to the next question.