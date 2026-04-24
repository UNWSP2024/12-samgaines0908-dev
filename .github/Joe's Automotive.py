#Author: Sam Gaines
#Date: 4/24/2026
#Title:  Joe's Automotive

import tkinter as tk

def calculate_total_charge():
    total = 0
    if oil_change_var.get():
        total +=30
    if lube_change_var.get():
        total +=20
    if radiator_flush_var.get():
        total +=40
    if transmission_fluid_var.get():
        total +=100
    if inspection_var.get():
        total += 35
    if muffler_replacement_var.get():
        total += 200
    if tire_rotation_var.get():
        total += 20

    result_Label.config(text=f"${total}")

window=tk.Tk()
window.title("Joe Automotive")

oil_change_var=tk.IntVar()
lube_change_var=tk.IntVar()
radiator_flush_var=tk.IntVar()
transmission_fluid_var=tk.IntVar()
inspection_var=tk.IntVar()
muffler_replacement_var=tk.IntVar()
tire_rotation_var=tk.IntVar()

tk.Checkbutton(window, text="Oil Change $30", variable=oil_change_var).pack(anchor="w")
tk.Checkbutton(window, text="Lube Job $15", variable=lube_change_var).pack(anchor="w")
tk.Checkbutton(window, text="Radiator Flush $40", variable=radiator_flush_var).pack(anchor="w")
tk.Checkbutton(window, text="Transmission Fluid $100", variable=transmission_fluid_var).pack(anchor="w")
tk.Checkbutton(window, text="Inspection $35", variable=inspection_var).pack(anchor="w")
tk.Checkbutton(window, text="Muffler Replacement $200", variable=muffler_replacement_var).pack(anchor="w")
tk.Checkbutton(window, text="Tire Rotation $20", variable=tire_rotation_var).pack(anchor="w")

tk.Button(window, text="Calculate Total", command=calculate_total_charge).pack()

result_Label=tk.Label(window,text="Total Charge: $0.00")
result_Label.pack()

window.mainloop()