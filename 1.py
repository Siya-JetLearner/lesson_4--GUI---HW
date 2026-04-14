
import tkinter as tk
from tkinter import ttk

def place_order():
    pass

root = tk.Tk()
root.title("Morning Bakery")


menu = tk.Menu(root)
menu.add_command(label="Options")
menu.add_command(label="Exit", command=root.quit)
root.config(menu=menu)


frame = ttk.Frame(root, padding="10")
frame.pack()


donuts_label = ttk.Label(frame, text="Donuts ($2)")
donuts_label.pack(pady=10)
donuts_spinbox = tk.Spinbox(frame, from_=0, to=12)
donuts_spinbox.pack(pady=10)

muffins_label = ttk.Label(frame, text="Muffins ($3)")
muffins_label.pack(pady=10)
muffins_spinbox = tk.Spinbox(frame, from_=0, to=12)
muffins_spinbox.pack(pady=10)


coffee_label = ttk.Label(frame, text="Coffee ($4)")
coffee_label.pack(pady=10)
coffee_spinbox = tk.Spinbox(frame, from_=0, to=5)
coffee_spinbox.pack(pady=10)


order_button = ttk.Button(frame, text="Place Order", command=place_order)
order_button.pack(pady=20)

root.mainloop()
