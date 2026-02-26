import math
import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("330x380")

history = []

entry = tk.Entry(window, width=20, font=("Arial", 20), borderwidth=5)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

#functions
def click(num):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(num))

def clear():
    entry.delete(0, tk.END)

def add():
    global first
    first = float(entry.get())
    global operation
    operation = "+"
    entry.delete(0, tk.END)

def minus():
    global first
    first = float(entry.get())
    global operation
    operation = "-"
    entry.delete(0, tk.END)

def multiply():
    global first
    first = float(entry.get())
    global operation
    operation = "*"
    entry.delete(0, tk.END)

def divide():
    global first
    first = float(entry.get())
    global operation
    operation = "/"
    entry.delete(0, tk.END)

def sqrt():
    try:
        num = float(entry.get())
        result = math.sqrt(num)
        entry.delete(0, tk.END)
        entry.insert(0, result)
        history.append(f"√{num} = {result}")
    except:
        entry.insert(0, "Error")

def power():
    global first
    first = float(entry.get())
    global operation
    operation = "^"
    entry.delete(0, tk.END)

def equal():
    try:
        second = float(entry.get())
        entry.delete(0, tk.END)

        if operation == "+":
            result = first + second
            entry.insert(0, result)
            history.append(f"{first} + {second} = {result}")

        elif operation == "-":
            result = first - second
            entry.insert(0, result)
            history.append(f"{first} - {second} = {result}")

        elif operation == "*":
            result = first * second
            entry.insert(0, result)
            history.append(f"{first} × {second} = {result}")

        elif operation == "/":
            if second != 0:
                result = first / second
                entry.insert(0, result)
                history.append(f"{first} ÷ {second} = {result}")
            else:
                entry.insert(0, "Error")

        elif operation == "^":
            result = first ** second
            entry.insert(0, result)
            history.append(f"{first} ^ {second} = {result}")

    except:
        entry.insert(0, "Error")

def show_history():
    history_window = tk.Toplevel()
    history_window.title("History")
    history_window.geometry("250x300")

    text = tk.Text(history_window)
    text.pack()

    if len(history)!=0:
        for item in history:
            text.insert(tk.END, item + "\n")
    else:
        text.insert(tk.END, "No History")

#buttons        
b0 = tk.Button(window, text="0", width=6, height=3, command=lambda: click(0))
b1 = tk.Button(window, text="1", width=6, height=3, command=lambda: click(1))
b2 = tk.Button(window, text="2", width=6, height=3, command=lambda: click(2))
b3 = tk.Button(window, text="3", width=6, height=3, command=lambda: click(3))
b4 = tk.Button(window, text="4", width=6, height=3, command=lambda: click(4))
b5 = tk.Button(window, text="5", width=6, height=3, command=lambda: click(5))
b6 = tk.Button(window, text="6", width=6, height=3, command=lambda: click(6))
b7 = tk.Button(window, text="7", width=6, height=3, command=lambda: click(7))
b8 = tk.Button(window, text="8", width=6, height=3, command=lambda: click(8))
b9 = tk.Button(window, text="9", width=6, height=3, command=lambda: click(9))

b_dot = tk.Button(window, text=".", width=6, height=3, command=lambda: click("."))
b_add = tk.Button(window, text="+", width=6, height=4, command=add)
b_minus = tk.Button(window, text="-", width=6, height=3, command=minus)
b_mul = tk.Button(window, text="×", width=6, height=3, command=multiply)
b_div = tk.Button(window, text="÷", width=6, height=3, command=divide)
b_sqrt = tk.Button(window, text="√", width=6, height=3, command=sqrt)
b_eq = tk.Button(window, text="=", width=6, height=3, command=equal)
b_clear = tk.Button(window, text="C", width=6, height=3, command=clear)
b_power = tk.Button(window, text="^", width=6, height=3, command=power)
b_history = tk.Button(window, text="H", width=6, height=3, command=show_history)

#Top Row
b_clear.grid(row=1, column=0)
b_sqrt.grid(row=1, column=1)
b_power.grid(row=1, column=2)
b_history.grid(row=1, column=3)

#Row 2
b7.grid(row=2, column=0)
b8.grid(row=2, column=1)
b9.grid(row=2, column=2)
b_div.grid(row=2, column=3)

#Row 3
b4.grid(row=3, column=0)
b5.grid(row=3, column=1)
b6.grid(row=3, column=2)
b_mul.grid(row=3, column=3)

#Row 4
b1.grid(row=4, column=0)
b2.grid(row=4, column=1)
b3.grid(row=4, column=2)
b_minus.grid(row=4, column=3)

#Row 5
b0.grid(row=5, column=0)
b_dot.grid(row=5, column=1)
b_eq.grid(row=5, column=2)
b_add.grid(row=5, column=3)

window.mainloop()