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
      

