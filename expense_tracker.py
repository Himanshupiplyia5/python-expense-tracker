"""""
Expense Tracker CLI Application
Author :Himanshu Piplyia
Description:
-Add and Track expenses by category
-Save data to file
-Load previous records
-View Spending summary
"""
import os

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def load_expenses(expenses):
    # Check if the file exists
    if os.path.exists("expenses2.txt"):
        load_old_data = input("Load old data?(y/n): ").lower()
        if load_old_data == 'y':
            try:
                # Read from file and load data into the expression directory
                with open("expenses2.txt", "r")as f:
                    for line in f:
                        # Ensure the line is not empty or malformed
                        if line.strip():  # Ensures the line is not empty or malformed
                            category, amount = line.strip().split(",")
                            expenses[category] = expenses.get(category, 0)+float(amount)
                print("Data loaded successfully.")
            except ValueError:
                print("Error in data format.Skipping invalid line.")
        else:
            print("Starting fresh.No old data will be loaded.")
    else:
        print("No previous data found.Starting fresh.")
        # If the file doesn't exist, create it as an empty file
        with open("expenses2.txt", "w")as f:
            pass


def reset_file():
    choice = input(
        "Type'reset' to clear  the data or press Enter to continue: ").lower()

    if choice == 'reset':
        # Ensure the file exists before resetting
        open("expenses2.txt", "w").close()
        print("File reset successfully.All in-memory data has been cleared.")
        print("You can enter new expenses.")
        return True
    return False


def add_expenses(expenses):
    n = get_int("How many expenses: ")
    # ---Write a file---
    with open("expenses2.txt", "a")as f:
        for _ in range(n):
            category = input("Category: ").lower()
            amount = get_float("Amount: ")
            if amount < 0:
                print("Amount can't be negative. ")
                continue
            f.write(f"{category},{amount}\n")
            # Update the expenses dictionary with new data(values added in dictionary for processing)
            expenses[category] = expenses.get(category, 0)+float(amount)


def show_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
    else:
        print("\nTotal Spending:", sum(expenses.values()))
        print("Spending per category:")
        for cat, amt in expenses.items():
            print(f"{cat} = {amt:.2f}")
        if expenses:
            highest = max(expenses, key=expenses.get)
            print(f"Highest spending category:{highest},{expenses[highest]:.2f}")


def main():
    expenses = {}
    data_loaded=False

    while True:
        print("\n---Expenses Tracker Menu---")
        print("1.Load old data")
        print("2.Add Expenses")
        print("3.Show summary")
        print("4.Reset Data")
        print("5.Exit")

        choice = input("Choose an option: ")

        if choice not in{"1","2","3","4","5"}:
            print("Please choose a valid option.")
            continue
        elif choice == "1":
            if data_loaded:
                print("Data already loaded.")
            else:
                load_expenses(expenses)
                data_loaded=True
        elif choice == "2":
            add_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            reset_file()
            expenses.clear()
            data_loaded=False
        elif choice == "5":
            print("Goodbye!Thanks for using the Expense Tracker.👋")
            break
        else:
            print("Invalid choice.Try again")


if __name__ == "__main__":
    main()