from datetime import datetime

date_format = "%d-%m-%Y"
CATEGORIES = {"I": "Income", "E": "Expense"}

def get_date(prompt, allow_default=False):
    while True:
        date_str = input(prompt)
        if allow_default and not date_str:
            return datetime.today().strftime(date_format)
        try:
            valid_date = datetime.strptime(date_str, date_format)
            return valid_date.strftime(date_format)
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY.")
            return get_date(prompt, allow_default)

def get_amount():
    
        try:
            amount = float(input("Enter the amount: "))
            if amount <= 0:
                print("Amount must be a positive number.")
            return amount            
        except ValueError as e:
            print(e)
            return get_amount()

def get_category():
    category = input("Enter the category ('I' for income, 'E' for expense): ").upper()
    if category not in CATEGORIES:
        print("Invalid category. Please enter 'I' for income or 'E' for expense.")
        return get_category()
    return CATEGORIES[category]

def get_description():
    description = input("Enter a description (optional): ")