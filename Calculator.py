import tkinter as tk

# Create main window
window = tk.Tk() #window create
window.title("Simple Calculator")
window.geometry("600x400") # Size of window

# Function to perform calculation
def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            if num2 == 0:
                result_label.config(text="Error: Cannot divide by zero")
                return
            result = num1 / num2

        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers!")

# First number
label1 = tk.Label(window, text="Enter the first number:", font=("Times New Roman", 18))
label1.place(x=10, y=20)
entry1 = tk.Entry(window, font=("Times New Roman", 14))
entry1.place(x=300, y=25)

# Second number
label2 = tk.Label(window, text="Enter the second number:", font=("Times New Roman", 18))
label2.place(x=10, y=70)
entry2 = tk.Entry(window, font=("Times New Roman", 14))
entry2.place(x=300, y=75)

# Buttons for operations
add_btn = tk.Button(window, text="Add",font=("Times New Roman", 14), command=lambda: calculate("add"))
add_btn.place(x=50, y=150)

sub_btn = tk.Button(window, text="Subtract",font=("Times New Roman", 14), command=lambda: calculate("sub"))
sub_btn.place(x=180, y=150)

mul_btn = tk.Button(window, text="Multiply",font=("Times New Roman", 14), command=lambda: calculate("mul"))
mul_btn.place(x=310, y=150)

div_btn = tk.Button(window, text="Divide",font=("Times New Roman", 14), command=lambda: calculate("div"))
div_btn.place(x=440, y=150)

# Label to display result
result_label = tk.Label(window, text="", font=("Times New Roman", 20), fg="blue")
result_label.place(x=200, y=250)

# Start the GUI loop
window.mainloop()

