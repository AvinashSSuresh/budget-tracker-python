from tkinter import *
from tkinter import messagebox
import os

def signup():

    username = username_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()
    confirm_password = confirm_entry.get()

    # Validation
    if username == "" or email == "" or password == "" or confirm_password == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields"
        )
        return

    if password != confirm_password:
        messagebox.showerror(
            "Error",
            "Passwords do not match"
        )
        return

    if len(password) < 6:
        messagebox.showerror(
            "Error",
            "Password must be at least 6 characters"
        )
        return

    try:

        # Create file if it doesn't exist
        if not os.path.exists("users.txt"):
            open("users.txt", "w").close()

        # Check duplicate username
        with open("users.txt", "r") as file:

            users = file.readlines()

            for user in users:

                data = user.strip().split(",")

                if len(data) >= 1:

                    if data[0] == username:

                        messagebox.showerror(
                            "Error",
                            "Username already exists"
                        )
                        return

        # Save user
        with open("users.txt", "a") as file:

            file.write(
                f"{username},{email},{password}\n"
            )

        messagebox.showinfo(
            "Success",
            "Account Created Successfully"
        )

        print("Saved Successfully")

        # Clear fields
        username_entry.delete(0, END)
        email_entry.delete(0, END)
        password_entry.delete(0, END)
        confirm_entry.delete(0, END)

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


# ---------------- GUI ---------------- #

root = Tk()

root.title("Personal Budget Tracker - Sign Up")
root.geometry("400x400")

Label(
    root,
    text="SIGN UP",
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
    text="Email"
).pack()

email_entry = Entry(
    root,
    width=30
)
email_entry.pack(pady=5)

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

Label(
    root,
    text="Confirm Password"
).pack()

confirm_entry = Entry(
    root,
    show="*",
    width=30
)
confirm_entry.pack(pady=5)

Button(
    root,
    text="Sign Up",
    command=signup,
    width=15
).pack(pady=20)

root.mainloop()