from query_runner import run_query
from challenges import run_challenges

running = True
menu_items = ["1. Run a query", "2. Take a challenge", "3. Exit"]

while running:
    print("\n ---MENU---")
    print(*menu_items)
    user_input = input("Please make a selection: ")
    if user_input == "1":
        query = input("Please enter a query using SELECT only: ")
        run_query(query)
    elif user_input == "2":
        print("Please answer the following questions")
        run_challenges()
    elif user_input == "3":
        print("Goodbye")
        break
    else:
        print("Please make a valid select. Please enter 1, 2, or 3.")

