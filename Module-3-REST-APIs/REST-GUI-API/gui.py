

import tkinter as tk

from tkinter import messagebox

import requests

import re

def submit_purchase():

    product_id = product_entry.get().strip()

    description = description_entry.get().strip()

    name = name_entry.get().strip()

    email = email_entry.get().strip()

    price_text = price_entry.get().strip()

    if not all([product_id, description, name, email, price_text]):

        messagebox.showerror("Error", "Please complete all fields.")

        return

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):

        messagebox.showerror("Error", "Enter a valid email address.")

        return

    try:

        price = float(price_text)

        if not 0 <= price <= 1000:

            raise ValueError

    except ValueError:

        messagebox.showerror(

            "Error", "Price must be between $0 and $1,000."

        )

        return

    purchase = {

        "product_id": product_id,

        "description": description,

        "customer_name": name,

        "email": email,

        "price": price,

        "online": bool(online_var.get())

    }

    try:

        response = requests.post(

            "http://127.0.0.1:5001/purchase",

            json=purchase,

            timeout=5

        )

        response.raise_for_status()

        result = response.json()

        messagebox.showinfo("API Response", result["message"])

    except (requests.RequestException, ValueError, KeyError) as error:

        messagebox.showerror("API Error", str(error))

root = tk.Tk()

root.title("Purchase Information")

root.geometry("400x400")

fields = [

    ("Product ID", "product"),

    ("Description", "description"),

    ("Customer Name", "name"),

    ("Email Address", "email"),

    ("Price", "price")

]

entries = {}

for label, key in fields:

    tk.Label(root, text=label).pack()

    entry = tk.Entry(root, width=40)

    entry.pack(pady=3)

    entries[key] = entry

product_entry = entries["product"]

description_entry = entries["description"]

name_entry = entries["name"]

email_entry = entries["email"]

price_entry = entries["price"]

online_var = tk.BooleanVar()

tk.Checkbutton(

    root,

    text="Online Purchase (unchecked = In-Store)",

    variable=online_var

).pack(pady=10)

tk.Button(

    root,

    text="Submit Purchase",

    command=submit_purchase

).pack(pady=10)

root.mainloop()
