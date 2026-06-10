from logic import Login
import tkinter as tk

login = Login()

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")


entry = tk.Entry(root, width=25)
entry.grid(row=0, column=0, columnspan=4)


def press(value):
    entry.insert(tk.END, value)


def calculat():
    expression = entry.get()

    lst = login.parse(expression)
    result = login.hesab(lst)

    entry.delete(0, tk.END)
    entry.insert(0, str(result))

    login.save_history(expression,result)


def clear():
    entry.delete(0, tk.END)


def show_history():
    print(login.load_history())


# ---------------- Buttons ----------------

buttons = [
    ("7",1,0),("8",1,1),("9",1,2),("*",1,3),
    ("4",2,0),("5",2,1),("6",2,2),("-",2,3),
    ("1",3,0),("2",3,1),("3",3,2),("+",3,3),
    ("0",4,1),("/",4,2),
]

for (text, r, c) in buttons:
    tk.Button(root, text=text, width=5, height=2,
              command=lambda t=text: press(t)).grid(row=r, column=c)

tk.Button(root, text="=", width=5, height=2, command=calculat).grid(row=4, column=0)
tk.Button(root, text="C", width=5, height=2, command=clear).grid(row=4, column=3)
tk.Button(root, text="history", command=show_history).grid(row=5, column=1)


root.mainloop()
