#Author: Sam Gaines
#Date: 4/24/2026
#Title: MPG Calculator

import tkinter as tk

def calculator():
    try:
        gallons = float(gallons_entry.get())
        miles= float(miles_entry.get())

        mpg= miles/gallons
        result_label.config(text="MPG = "+str(mpg))
    except ValueError:
        result_label.config(text="Please enter a number")


window=tk.Tk()
window.title("Gas Milage Calculator")

tk.Label(window,text="Gallons of Gas:").grid(row=0,column=0)
tk.Label(window,text="Miles:").grid(row=1,column=0)

gallons_entry=tk.Entry(window,width=10)
gallons_entry.grid(row=0,column=1)

miles_entry=tk.Entry(window,width=10)
miles_entry.grid(row=1,column=1)

calculator_button=tk.Button(window,text="Calculate",command=calculator)
calculator_button.grid(row=2,column=0)

result_label=tk.Label(window,text="MPG:")
result_label.grid(row=2,column=1)

window.mainloop()