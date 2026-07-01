import tkinter as tk

# -------------------------
# Calculator Functions
# -------------------------
expression = ""

def press(value):
    global expression
    expression += str(value)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def calculate():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

# -------------------------
# Main Window
# -------------------------
root = tk.Tk()
root.title("Modern Calculator")
root.geometry("480x650")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

equation = tk.StringVar()

# Display
display = tk.Entry(
    root,
    textvariable=equation,
    font=("Segoe UI", 28, "bold"),
    bd=0,
    bg="#313244",
    fg="white",
    justify="right",
)
display.pack(fill="both", padx=15, pady=20, ipady=20)

# -------------------------
# Button Style
# -------------------------
btn_font = ("Segoe UI", 18, "bold")

def create_button(text, row, col, color, command):
    btn = tk.Button(
        button_frame,
        text=text,
        font=btn_font,
        bg=color,
        fg="white",
        bd=0,
        activebackground="#585B70",
        activeforeground="white",
        command=command,
        cursor="hand2"
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

button_frame = tk.Frame(root, bg="#1E1E2E")
button_frame.pack(expand=True, fill="both", padx=10, pady=10)

# Grid config
for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)

# -------------------------
# Buttons
# -------------------------
buttons = [
    ("C", 0, 0, "#F38BA8", clear),
    ("(", 0, 1, "#89B4FA", lambda: press("(")),
    (")", 0, 2, "#89B4FA", lambda: press(")")),
    ("/", 0, 3, "#FAB387", lambda: press("/")),

    ("7", 1, 0, "#45475A", lambda: press("7")),
    ("8", 1, 1, "#45475A", lambda: press("8")),
    ("9", 1, 2, "#45475A", lambda: press("9")),
    ("*", 1, 3, "#FAB387", lambda: press("*")),

    ("4", 2, 0, "#45475A", lambda: press("4")),
    ("5", 2, 1, "#45475A", lambda: press("5")),
    ("6", 2, 2, "#45475A", lambda: press("6")),
    ("-", 2, 3, "#FAB387", lambda: press("-")),

    ("1", 3, 0, "#45475A", lambda: press("1")),
    ("2", 3, 1, "#45475A", lambda: press("2")),
    ("3", 3, 2, "#45475A", lambda: press("3")),
    ("+", 3, 3, "#FAB387", lambda: press("+")),

    ("0", 4, 0, "#45475A", lambda: press("0")),
    (".", 4, 1, "#45475A", lambda: press(".")),
    ("=", 4, 2, "#A6E3A1", calculate),
]

for text, row, col, color, cmd in buttons:
    create_button(text, row, col, color, cmd)

# ปุ่ม = กว้าง 2 ช่อง
equal_btn = tk.Button(
    button_frame,
    text="=",
    font=btn_font,
    bg="#A6E3A1",
    fg="black",
    bd=0,
    command=calculate,
    cursor="hand2"
)
equal_btn.grid(row=4, column=2, columnspan=2,
               sticky="nsew", padx=5, pady=5)

root.mainloop()