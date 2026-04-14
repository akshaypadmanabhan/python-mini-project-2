''' a global list used to store the expense deatails '''

expenses = []

def add_expense(amount :int , catergory:str , description:str):
       if amount >0:
          expense = {'expense amount': amount ,
                      'type of expense': catergory ,
                       'description': description}
          expenses.append(expense)

          return expenses
       else :
           raise ValueError('expenses is 0 or less than zero')

def calculate_total_expense(expenses):
    total_expense =0 
    for expenses in expenses :
           total_expense +=expense['amount']

    return total_expense
      

def calculate_total_by_category(category: str) -> float:
    """
    Calculate total expenses for a specific category.

    Args:
        category (str): The category to filter by.

    Returns:
        float: Total amount for that category.
    """
    total = 0

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total += expense["amount"]

    return total

def show_expenses() -> None:
    """
    Display all stored expenses.

    Returns:
        None
    """
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nAll Expenses:")
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['category']} - "
            f"{expense['description']} : ${expense['amount']}"
        )

def run_tests() -> None:
    """
    Execute example expense scenarios.
    """
    try:
        add_expense(50, "Food", "Groceries")
        add_expense(20, "Transport", "Taxi")
        add_expense(100, "Food", "Restaurant")
        add_expense(0, "Entertainment", "Cinema")  # Invalid example

    except ValueError as error:
        print("Error:", error)

    print("\nTotal Expenses:", calculate_total_expenses())
    print("Total Food Expenses:", calculate_total_by_category("Food"))

    print(show_expenses())
