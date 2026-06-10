from logic import Login
import tkinter as tk


login = Login()

root = tk.Tk()
root.title("Calculator")
root.geometry("300x450")


# -----------------------------
# نمایشگر
# -----------------------------
entry = tk.Entry(root, width=20)
entry.grid(row=0, column=0, columnspan=4)


# -----------------------------
# توابع
# -----------------------------
def press(value):
    entry.insert(tk.END, value)


def calculat():
    expression = entry.get()

    lst = login.parse(expression)
    result = login.hesab(lst)

    entry.delete(0, tk.END)
    entry.insert(0, str(result))

    login.save_history()


def show_history():
    print(login.load_history())


def clear():
    entry.delete(0, tk.END)


# -----------------------------
# دکمه‌ها
# -----------------------------
btn1 = tk.Button(root, text="1", width=10, height=3, command=lambda: press("1"))
btn1.grid(row=1, column=0)

btn2 = tk.Button(root, text="2", width=10, height=3, command=lambda: press("2"))
btn2.grid(row=1, column=1)

btn3 = tk.Button(root, text="3", width=10, height=3, command=lambda: press("3"))
btn3.grid(row=1, column=2)

btn_mul = tk.Button(root, text="*", width=10, height=3, command=lambda: press("*"))
btn_mul.grid(row=1, column=3)


btn4 = tk.Button(root, text="4", width=10, height=3, command=lambda: press("4"))
btn4.grid(row=2, column=0)

btn5 = tk.Button(root, text="5", width=10, height=3, command=lambda: press("5"))
btn5.grid(row=2, column=1)

btn6 = tk.Button(root, text="6", width=10, height=3, command=lambda: press("6"))
btn6.grid(row=2, column=2)

btn_minus = tk.Button(root, text="-", width=10, height=3, command=lambda: press("-"))
btn_minus.grid(row=2, column=3)


btn7 = tk.Button(root, text="7", width=10, height=3, command=lambda: press("7"))
btn7.grid(row=3, column=0)

btn8 = tk.Button(root, text="8", width=10, height=3, command=lambda: press("8"))
btn8.grid(row=3, column=1)

btn9 = tk.Button(root, text="9", width=10, height=3, command=lambda: press("9"))
btn9.grid(row=3, column=2)

btn_plus = tk.Button(root, text="+", width=10, height=3, command=lambda: press("+"))
btn_plus.grid(row=3, column=3)


btn_equal = tk.Button(root, text="=", width=10, height=3, command=calculat)
btn_equal.grid(row=4, column=0)

btn0 = tk.Button(root, text="0", width=10, height=3, command=lambda: press("0"))
btn0.grid(row=4, column=1)

btn_div = tk.Button(root, text="/", width=10, height=3, command=lambda: press("/"))
btn_div.grid(row=4, column=2)

btn_clear = tk.Button(root, text="C", width=10, height=3, command=clear)
btn_clear.grid(row=4, column=3)


btn_history = tk.Button(root, text="history", width=10, height=3, command=show_history)
btn_history.grid(row=5, column=1)


root.mainloop()