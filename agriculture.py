import tkinter as tk
from tkinter import messagebox

def calculate():
    farmer = farmer_entry.get()
    crop = crop_entry.get()
    area = float(area_entry.get())
    yield_per_acre = float(yield_entry.get())

    total = area * yield_per_acre

    result.config(text=f"Farmer: {farmer}\nCrop: {crop}\nArea: {area} acres\nTotal Yield: {total} kg")

def clear():
    farmer_entry.delete(0, tk.END)
    crop_entry.delete(0, tk.END)
    area_entry.delete(0, tk.END)
    yield_entry.delete(0, tk.END)
    result.config(text="")

root = tk.Tk()
root.title("Agriculture Management System")
root.geometry("500x450")

tk.Label(root, text="Agriculture Management System",
         font=("Arial", 18, "bold")).pack(pady=20)

tk.Label(root, text="Farmer Name").pack()
farmer_entry = tk.Entry(root)
farmer_entry.pack()

tk.Label(root, text="Crop Name").pack()
crop_entry = tk.Entry(root)
crop_entry.pack()

tk.Label(root, text="Land Area (acres)").pack()
area_entry = tk.Entry(root)
area_entry.pack()

tk.Label(root, text="Yield per Acre (kg)").pack()
yield_entry = tk.Entry(root)
yield_entry.pack()

tk.Button(root, text="Calculate Yield",
          command=calculate).pack(pady=15)

tk.Button(root, text="Clear",
          command=clear).pack()

result = tk.Label(root, text="", font=("Arial", 12))
result.pack(pady=20)

root.mainloop()