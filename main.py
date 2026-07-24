from tkinter import *
from tkinter import messagebox, ttk
import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------- BUDGET DASHBOARD ---------------- #

def open_budget_dashboard():

    budget = Toplevel()
    budget.title("Personal Budget Tracker")
    budget.geometry("750x650")

    expenses = []

    income_value = 0
    total_expense_value = 0
    balance_value = 0

    Label(
        budget,
        text="PERSONAL BUDGET TRACKER",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    Label(budget, text="Monthly Income").pack()
    income_entry = Entry(budget, width=30)
    income_entry.pack(pady=5)

    Label(budget, text="Expense Category").pack()
    category_entry = Entry(budget, width=30)
    category_entry.pack(pady=5)

    Label(budget, text="Expense Amount").pack()
    amount_entry = Entry(budget, width=30)
    amount_entry.pack(pady=5)

    table = ttk.Treeview(
        budget,
        columns=("Category", "Amount"),
        show="headings",
        height=8
    )

    table.heading("Category", text="Category")
    table.heading("Amount", text="Amount")

    table.pack(pady=10)

    result_label = Label(
        budget,
        text="",
        font=("Arial", 12, "bold")
    )
    result_label.pack(pady=10)

    def add_expense():

        category = category_entry.get()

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

        except:
            messagebox.showerror(
                "Error",
                "Enter valid amount"
            )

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

        except:
            messagebox.showerror(
                "Error",
                "Enter valid income"
            )

    def show_pie_chart():

        if len(expenses) == 0:
            messagebox.showwarning(
                "Warning",
                "No expenses available"
            )
            return

        categories = [x[0] for x in expenses]
        amounts = [x[1] for x in expenses]

        plt.figure(figsize=(6, 6))

        plt.pie(
            amounts,
            labels=categories,
            autopct="%1.1f%%"
        )

        plt.title("Expense Distribution")
        plt.show()

    def save_excel():

        if len(expenses) == 0:
            messagebox.showwarning(
                "Warning",
                "No data to save"
            )
            return

        expense_df = pd.DataFrame(
            expenses,
            columns=["Category", "Amount"]
        )

        summary_df = pd.DataFrame({
            "Income": [income_value],
            "Total Expense": [total_expense_value],
            "Balance": [balance_value]
        })

        with pd.ExcelWriter(
            "budget.xlsx",
            engine="openpyxl"
        ) as writer:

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
            "Data saved to budget.xlsx"
        )

        os.startfile("budget.xlsx")

    def clear_all():

        expenses.clear()

        for row in table.get_children():
            table.delete(row)

        result_label.config(text="")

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


# ---------------- LOGIN ---------------- #

def login():

    username = username_entry.get()
    password = password_entry.get()

    try:

        with open("users.txt", "r") as file:

            users = file.readlines()

        for user in users:

            data = user.strip().split(",")

            if len(data) >= 3:

                if (
                    username == data[0]
                    and password == data[2]
                ):

                    messagebox.showinfo(
                        "Success",
                        "Login Successful"
                    )

                    open_budget_dashboard()
                    return

        messagebox.showerror(
            "Error",
            "Invalid Username Or Password"
        )

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "users.txt not found"
        )


# ---------------- LOGIN WINDOW ---------------- #

root = Tk()

root.title("Personal Budget Tracker Login")
root.geometry("400x300")

Label(
    root,
    text="LOGIN",
    font=("Arial", 18, "bold")
).pack(pady=20)

Label(root, text="Username").pack()

username_entry = Entry(
    root,
    width=30
)
username_entry.pack(pady=5)

Label(root, text="Password").pack()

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