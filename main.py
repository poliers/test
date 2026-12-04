import pandas as pd
import csv  
from datetime import datetime
from data_entry import get_date, get_amount, get_category, get_description
import matplotlib.pyplot as plt

class CSV:
    CSV_FILE = "finance.csv"
    COLUMNS = ["date", "amount", "category", "description"]
    format = "%d-%m-%Y"

    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(cls, date, amount, category, description):
        entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }
        with open(cls.CSV_FILE, mode='a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=cls.COLUMNS)
            writer.writerow(entry)
        print("Entry added successfully")

    @classmethod
    def get_transactions(cls,start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=cls.format)
        start_date = datetime.strptime(start_date, cls.format)
        end_date = datetime.strptime(end_date, cls.format)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask] 

        if filtered_df.empty:
            print("No transactions found in the specified date range.")
        else:
            print(filtered_df.to_string(index=False, 
                    formatters={"date": lambda x: x.strftime(cls.format)}))
            total_income = filtered_df[filtered_df["category"] == "Income"]["amount"].sum()
            total_expense = filtered_df[filtered_df["category"] == "Expense"]["amount"].sum()
            print(f"\nTotal Income: {total_income}")
            print(f"Total Expense: {total_expense}")
            print(f"Net Savings: {total_income - total_expense}")

        return filtered_df

def add():
    CSV.initialize_csv()
    date = get_date("Enter the date of transaction (DD-MM-YYYY): ", allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_description()
    CSV.add_entry(date, amount, category, description)

def plot_transactions(df):
    if df.empty:
        print("No transactions to plot.")
        return

    df = df.set_index("date")
    date_range = pd.date_range(df.index.min(), df.index.max(), freq="D")

    income_df = (
        df[df["category"] == "Income", "amount"]
        .resample("D").sum().reindex(date_range, fill_value=0)
    )
    expense_df = (
        df[df["category"] == "Expense", "amount"]
        .resample("D").sum().reindex(date_range, fill_value=0)
    )

    plt.figure(figsize=(10, 5))
    plt.plot(income_df.index, income_df, label="Income", color="g")
    plt.plot(expense_df.index, expense_df, label="Expense", color="r")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income and Expense Summary")
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    while True:
        print("\n1. Add a new transaction")
        print("2. View transactions within a date range")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add()
        elif choice == "2":
            start_date = get_date("Enter the start date (DD-MM-YYYY): ")
            end_date = get_date("Enter the end date (DD-MM-YYYY): ")
            df = CSV.get_transactions(start_date, end_date)
            if input("Do you want to see a plot? (y/n) ").lower() == "y":
                plot_transactions(df)
        elif choice == "3":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")

if __name__ == "__main__":
    main()