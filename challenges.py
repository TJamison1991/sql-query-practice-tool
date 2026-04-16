from query_runner import run_query

## build challenges list with nested dict
challenges = [
    {
        "prompt": "Run a query that returns all the customers in the database",
        "hint": "In SQL, * means we want everything from that specific table",
        "solution": "SELECT * FROM customers"
    },
    {
        "prompt": "Run a query that returns only the product_id column from the products table",
        "hint": "Instead of SELECT *, we want to identify the column name...",
        "solution": "SELECT product_id FROM products"
    },
    {
        "prompt": "Run a query that returns only orders where the quantity is greater than 2",
        "hint": "Here we want to utilize the WHERE statement",
        "solution": "SELECT * FROM orders WHERE quantity > 2"
    }
]

## function for challenging the user
def run_challenges():
    for index, challenge in enumerate(challenges):
        prompts = challenge.get("prompt")
        hints = challenge.get("hint")
        solutions = challenge.get("solution")
        question_number = index + 1
        print(f"Challenge #{question_number}: {prompts}")
        print(f"{hints}")
        user_input = input("Please enter your query: ")
        run_query(user_input)
        user_input = user_input.strip()
        if user_input.upper() == solutions.upper():
            if question_number < len(challenges):
                print("Correct! Great job. Next challenge")
            else:
                print("Correct! You have completed all the challenges!")
        else:
            print(f"Not quite. The correct query is {solutions}")

## call function
if __name__ == "__main__":
    run_challenges()