import tkinter as tk
from tkinter import messagebox


# --- Calculate Button Logic ---
def calculate():
    try:
        price    = float(price_input.get())
        discount = float(discount_input.get())
        quantity = int(quantity_input.get())

        # Validation checks
        if price < 0 or discount < 0 or quantity < 0:
            messagebox.showerror("Invalid Input", "Values cannot be negative.")
            return

        if discount > 100:
            messagebox.showerror("Invalid Input", "Discount cannot exceed 100%.")
            return

        # Math
        original_total  = price * quantity
        discount_amount = original_total * (discount / 100)
        final_price     = original_total - discount_amount

        # Update result labels
        original_total_label.config(text=f"Original Total:   Rp. {original_total:,.2f}")
        discount_amount_label.config(text=f"Discount Amount:  Rp. {discount_amount:,.2f}")
        final_price_label.config(text=f"Final Price:      Rp. {final_price:,.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")


# --- Clear Button Logic ---
def clear():
    price_input.delete(0, tk.END)
    discount_input.delete(0, tk.END)
    quantity_input.delete(0, tk.END)

    original_total_label.config(text="Original Total:   Rp. 0.00")
    discount_amount_label.config(text="Discount Amount:  Rp. 0.00")
    final_price_label.config(text="Final Price:      Rp. 0.00")


# --- Window ---
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("400x420")
window.resizable(False, False)

# Title
title_label = tk.Label(window, text="Discount Calculator", font=("Arial", 16, "bold"))
title_label.pack(pady=(20, 10))

# --- Input Section ---
input_section = tk.Frame(window)
input_section.pack(pady=10)

price_label = tk.Label(input_section, text="Original Price (Rp.):", font=("Arial", 10))
price_label.grid(row=0, column=0, sticky="e", padx=10, pady=6)
price_input = tk.Entry(input_section, font=("Arial", 10), width=18)
price_input.grid(row=0, column=1, padx=10, pady=6)

discount_label = tk.Label(input_section, text="Discount (%):", font=("Arial", 10))
discount_label.grid(row=1, column=0, sticky="e", padx=10, pady=6)
discount_input = tk.Entry(input_section, font=("Arial", 10), width=18)
discount_input.grid(row=1, column=1, padx=10, pady=6)

quantity_label = tk.Label(input_section, text="Quantity:", font=("Arial", 10))
quantity_label.grid(row=2, column=0, sticky="e", padx=10, pady=6)
quantity_input = tk.Entry(input_section, font=("Arial", 10), width=18)
quantity_input.grid(row=2, column=1, padx=10, pady=6)

# --- Buttons ---
button_section = tk.Frame(window)
button_section.pack(pady=10)

calculate_button = tk.Button(button_section, text="Calculate", font=("Arial", 10), width=12, command=calculate)
calculate_button.grid(row=0, column=0, padx=8)
clear_button = tk.Button(button_section, text="Clear", font=("Arial", 10), width=12, command=clear)
clear_button.grid(row=0, column=1, padx=8)

# Separator line
separator = tk.Frame(window, height=1, bg="gray")
separator.pack(fill="x", padx=20, pady=10)

# --- Result Section ---
result_section = tk.Frame(window)
result_section.pack(pady=5)

original_total_label  = tk.Label(result_section, text="Original Total:   Rp. 0.00", font=("Arial", 10))
discount_amount_label = tk.Label(result_section, text="Discount Amount:  Rp. 0.00", font=("Arial", 10), fg="red")
final_price_label     = tk.Label(result_section, text="Final Price:      Rp. 0.00", font=("Arial", 11, "bold"))

original_total_label.pack(anchor="w", pady=2)
discount_amount_label.pack(anchor="w", pady=2)
final_price_label.pack(anchor="w", pady=2)

# --- Start the app ---
window.mainloop()