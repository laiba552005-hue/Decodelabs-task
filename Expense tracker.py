def expense_tracker():
    # 1. Accumulator variable ko 0 se initialize kiya
    total_spent = 0.0

    print("=" * 40)
    print("   WELCOME TO EXPENSE TRACKER   ")
    print("=" * 40)
    print("Instructions: Enter your expenses one by one.")
    print("Type 'exit' or 'stop' when you are done to see the final total.\n")

    # 2. Continuous data entry ke liye while loop starting
    while True:
        user_input = input("Enter expense amount (or type 'exit'): ").strip().lower()

        # Termination condition (Loop se bahar nikalne ke liye)
        if user_input in ['exit', 'stop']:
            break

        try:
            # Input ko float mein convert kiya numerical precision ke liye
            expense = float(user_input)

            if expense < 0:
                print("Expense cannot be negative! Please enter a valid amount.")
                continue

            # 3. Main Logic: Math operation & Data Accumulation
            total_spent = total_spent + expense

            # Real-time update display karna
            print(f"-> Added: {expense:.2f} | Current Total: {total_spent:.2f}\n")

        except ValueError:
            print("Invalid input! Please enter a valid number or type 'exit'.\n")

    # 4. Final Conclusion & Total Output
    print("-" * 40)
    print("           PROJECT SUMMARY           ")
    print("-" * 40)
    print(f"Total Spent: {total_spent:.2f} INR")
    print("=" * 40)
    print("Congratulations! Milestone Completed Successfully. 🚀")


# Program ko run karne ke liye function call
if __name__ == "__main__":
    expense_tracker()