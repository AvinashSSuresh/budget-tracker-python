from tkinter import *
from tkinter import messagebox, ttk
import pandas as pd
import matplotlib.pyplot as plt
import os


# ---------------- BUDGET WINDOW ---------------- #

def open_budget_window():

    budget = Toplevel()
    budget.title("Personal Budget Tracker")
    budget.geometry("700x650")

    expenses = []

    income_value = 0
    total_expense_value = 0
    balance_value = 0

    Label(
        budget,
        text="Personal Budget Tracker",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    # Income
    Label(budget, text="Monthly Income").pack()

    income_entry = Entry(budget, width=30)
    income_entry.pack(pady=5)

    # Category
    Label(budget, text="Expense Category").pack()

    category_entry = Entry(budget, width=30)
    category_entry.pack(pady=5)

    # Amount
    Label(budget, text="Expense Amount").pack()

    amount_entry = Entry(budget, width=30)
    amount_entry.pack(pady=5)

    # Expense Table
    table = ttk.Treeview(
        budget,
        columns=("Category", "Amount"),
        show="headings",
        height=8
    )

    table.heading("Category", text="Category")
    table.heading("Amount", text="Amount")

    table.column("Category", width=250)
    table.column("Amount", width=150)

    table.pack(pady=15)

    # Result Label
    result_label = Label(
        budget,
        text="",
        font=("Arial", 12, "bold")
    )

    result_label.pack(pady=10)

    # -------- ADD EXPENSE -------- #

    def add_expense():

        category = category_entry.get().strip()

        if category == "":
            messagebox.showerror(
                "Error",
                "Enter Expense Category"
            )
            return

        try:

            amount = float(amount_entry.get())

            expenses.append([category, amount])

            table.insert(
                "",
                END,
                values=(category, amount)
            )

            category_entry.delete(0, END)
            amount_entry.delete(0, END)

            messagebox.showinfo(
                "Success",
                "Expense Added Successfully"
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter Valid Amount"
            )

    # -------- CALCULATE -------- #

    def calculate():

        nonlocal income_value
        nonlocal total_expense_value
        nonlocal balance_value

        try:

            income_value = float(
                income_entry.get()
            )

            total_expense_value = sum(
                amount for category, amount in expenses
            )

            balance_value = (
                income_value - total_expense_value
            )

            result_label.config(
                text=
                f"Income = ₹{income_value:.2f}\n"
                f"Total Expense = ₹{total_expense_value:.2f}\n"
                f"Balance = ₹{balance_value:.2f}"
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter Valid Income"
            )

    # -------- PIE CHART -------- #

    def show_pie_chart():

        if len(expenses) == 0:

            messagebox.showwarning(
                "Warning",
                "No Expenses Available"
            )
            return

        categories = []
        amounts = []

        for category, amount in expenses:

            categories.append(category)
            amounts.append(amount)

        plt.figure(figsize=(6, 6))

        plt.pie(
            amounts,
            labels=categories,
            autopct="%1.1f%%"
        )

        plt.title("Expense Distribution")
        plt.show()

    # -------- SAVE TO EXCEL -------- #

    def save_excel():

        if len(expenses) == 0:

            messagebox.showwarning(
                "Warning",
                "No Expenses To Save"
            )
            return

        # Expense Sheet
        expense_df = pd.DataFrame(
            expenses,
            columns=["Category", "Amount"]
        )

        # Summary Sheet
        summary_df = pd.DataFrame({

            "Income": [income_value],
            "Total Expense": [total_expense_value],
            "Balance": [balance_value]

        })

        file_name = "budget.xlsx"

        with pd.ExcelWriter(file_name) as writer:

            expense_df.to_excel(
                writer,
                sheet_name="Expenses",
                index=False
            )

            summary_df.to_excel(
                writer,
                sheet_name="Summary",
                index=False
            )

        messagebox.showinfo(
            "Success",
            "Data Saved Successfully"
        )

        os.startfile(file_name)

    # -------- CLEAR TABLE -------- #

    def clear_all():

        expenses.clear()

        for row in table.get_children():
            table.delete(row)

        result_label.config(text="")

        messagebox.showinfo(
            "Success",
            "All Expenses Cleared"
        )

    # -------- BUTTONS -------- #

    Button(
        budget,
        text="Add Expense",
        command=add_expense,
        width=20
    ).pack(pady=5)

    Button(
        budget,
        text="Calculate Budget",
        command=calculate,
        width=20
    ).pack(pady=5)

    Button(
        budget,
        text="Show Pie Chart",
        command=show_pie_chart,
        width=20
    ).pack(pady=5)

    Button(
        budget,
        text="Save To Excel",
        command=save_excel,
        width=20
    ).pack(pady=5)

    Button(
        budget,
        text="Clear All",
        command=clear_all,
        width=20
    ).pack(pady=5)


# ---------------- LOGIN FUNCTION ---------------- #

def login():

    username = username_entry.get()
    password = password_entry.get()

    try:

        with open("users.txt", "r") as file:

            users = file.readlines()

        for user in users:

            data = user.strip().split(",")

            if len(data) >= 3:

                saved_username = data[0]
                saved_password = data[2]

                if (
                    username == saved_username
                    and password == saved_password
                ):

                    messagebox.showinfo(
                        "Success",
                        "Login Successful"
                    )

                    open_budget_window()
                    return

        messagebox.showerror(
            "Error",
            "Invalid Username Or Password"
        )

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "users.txt File Not Found"
        )


# ---------------- LOGIN PAGE ---------------- #

root = Tk()

root.title("Login Page")
root.geometry("400x300")

Label(
    root,
    text="LOGIN",
    font=("Arial", 18, "bold")
).pack(pady=15)

Label(
    root,
    text="Username"
).pack()

username_entry = Entry(
    root,
    width=30
)

username_entry.pack(pady=5)

Label(
    root,
    text="Password"
).pack()

password_entry = Entry(
    root,
    show="*",
    width=30
)

password_entry.pack(pady=5)

Button(
    root,
    text="Login",
    command=login,
    width=15
).pack(pady=20)

root.mainloop()