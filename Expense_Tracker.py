
import tkinter as tk

main_window = tk.Tk()
main_window.title("Expense Tracker")
main_window.geometry("400x450")
main_window.configure(bg="white")

# Heading
tk.Label(
    main_window,
    text="Expense Tracker",
    font=("Arial", 16, "bold"),
    bg="white"
).pack(pady=10)

# Expense Name
tk.Label(main_window, text="Expense Name", bg="white").pack()
Expense_name = tk.Entry(main_window, width=30,bg = "red")
Expense_name.pack()

# Expense Amount
tk.Label(main_window, text="Expense Amount", bg="white").pack()
Expense_amount = tk.Entry(main_window, width=30,bg = "yellow")
Expense_amount.pack()

# Expense List
Expense_list = tk.Listbox(main_window, width=40, height=10, bg = "blue")
Expense_list.pack(pady=10)

# Add Expense Function
def ADD_Expense():
    Name = Expense_name.get()
    Expense = Expense_amount.get()

    if Name and Expense:
        Expense_list.insert(tk.END, f"{Name} : ₹{Expense}")

        Expense_name.delete(0, tk.END)
        Expense_amount.delete(0, tk.END)

# Add Button
tk.Button(
    main_window,
    text="Add Expense",
    command=ADD_Expense, bg = "Green"
).pack(pady=10)

main_window.mainloop()

