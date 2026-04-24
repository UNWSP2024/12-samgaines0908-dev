#Author: Sam Gaines
#Date: 4/24/2026
#Title: Long Distance Calls

import tkinter as tk
from tkinter import messagebox

def charge_calculator():
    try:
        minutes = float(minutes_entry.get())

        rates = {
            "day": 0.02,
            "evening": 0.12,
            "offpeak": 0.05,
        }

        rate = rates.get(rate_var.get())

        if rate is None:
            messagebox.showerror("Error", "Please select a rate")
            return

        charge = minutes * rate

        messagebox.showinfo("Charge", "The call charge is: ${0:.2f}".format(charge))

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number of minutes")


window = tk.Tk()
window.title("Long Distance Call Calculator")

rate_var = tk.StringVar()

tk.Radiobutton(window, text="Daytime ($0.02)", variable=rate_var, value="day").pack(anchor=tk.W)
tk.Radiobutton(window, text="Evening ($0.12)", variable=rate_var, value="evening").pack(anchor=tk.W)
tk.Radiobutton(window, text="Off-Peak ($0.05)", variable=rate_var, value="offpeak").pack(anchor=tk.W)

tk.Label(window, text="Please enter number of minutes:").pack(anchor=tk.W)

minutes_entry = tk.Entry(window)
minutes_entry.pack()

tk.Button(window, text="Calculate Charge", command=charge_calculator).pack()

window.mainloop()