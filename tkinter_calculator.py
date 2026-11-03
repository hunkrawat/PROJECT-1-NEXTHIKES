import tkinter as tk
import math
# NOTE: Enter numbers and operators by clicking the buttons only.
# The app tracks what was clicked separately from what's shown on screen,
# so typed input won't be calculated correctly.

# Memory buttons, in simple terms:
#   MC (Memory Clear)    - resets memory back to 0.                     e.g. memory=50, press MC -> memory=0
#   MR (Memory Recall)   - brings the stored number onto the screen.    e.g. memory=50, press MR -> screen shows 50
#   M+ (Memory Add)      - adds the on-screen number to memory.         e.g. memory=0, screen=20, press M+ -> memory=20
#   M- (Memory Subtract) - subtracts the on-screen number from memory.  e.g. memory=20, screen=5, press M- -> memory=15

#   CE (Clear Entry)  - clears back to the last operator instead of wiping everything.
#   e.g. expression="12+8", press CE -> expression="12+"


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("600x650")
        self.root.resizable(True, True)

        self.expression = ""
        self.memory = 0

        self.display_var = tk.StringVar()

        self.create_display()
        self.create_buttons()
        self.create_history_panel()

    def create_display(self):
        display = tk.Entry(
            self.root,
            textvariable=self.display_var,
            font=("Arial", 20),
            justify="right",
            bd=8,
            relief=tk.FLAT,
            bg="#f5f5f5"
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5, ipady=10)

    def create_buttons(self):
        buttons = [
            ("MC", 1, 0), ("MR", 1, 1), ("M+", 1, 2), ("M-", 1, 3),
            ("c",  2, 0), ("\u232B", 2, 1), ("\u221A", 2, 2), ("%", 2, 3),
            ("sin", 3, 0), ("cos", 3, 1), ("log", 3, 2), ("CE", 3, 3),
            ("7", 4, 0), ("8", 4, 1), ("9", 4, 2), ("/", 4, 3),
            ("4", 5, 0), ("5", 5, 1), ("6", 5, 2), ("*", 5, 3),
            ("1", 6, 0), ("2", 6, 1), ("3", 6, 2), ("-", 6, 3),
            ("0", 7, 0), (".", 7, 1), ("=", 7, 2), ("+", 7, 3),
        ]

        for (label, row, col) in buttons:
            btn = tk.Button(
                self.root,
                text=label,
                font=("Arial", 14),
                bd=1,
                relief=tk.RIDGE,
                command=lambda l=label: self.on_button_click(l)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=1, pady=1, ipady=8)

        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
        for i in range(8):
            self.root.grid_rowconfigure(i, weight=1)

    def create_history_panel(self):
        # shows a running list of past results next to the buttons
        history_label = tk.Label(self.root, text="History", font=("Arial", 12, "bold"))
        history_label.grid(row=0, column=4, columnspan=2, sticky="w", padx=(12, 0))

        self.history_list = tk.Listbox(self.root, font=("Arial", 11))
        self.history_list.grid(row=1, column=4, rowspan=6, sticky="nsew", padx=(12, 0), pady=5)

        scrollbar = tk.Scrollbar(self.root, command=self.history_list.yview)
        scrollbar.grid(row=1, column=5, rowspan=6, sticky="ns", pady=5)
        self.history_list.config(yscrollcommand=scrollbar.set)

        clear_history_btn = tk.Button(
            self.root, text="Clear History", font=("Arial", 11), command=self.clear_history
        )
        clear_history_btn.grid(row=7, column=4, columnspan=2, sticky="nsew", padx=(12, 5), pady=1)

        self.root.grid_columnconfigure(4, weight=1)
        self.root.grid_columnconfigure(5, weight=0)

    def add_to_history(self, line):
        self.history_list.insert(tk.END, line)
        self.history_list.yview(tk.END)  # auto-scroll to the newest entry

    def clear_history(self):
        self.history_list.delete(0, tk.END)

    def on_button_click(self, label):
        if label == "c":
            self.clear()
        elif label == "\u232B":
            self.backspace()
        elif label == "CE":
            self.clear_entry()
        elif label == "=":
            self.calculate()
        elif label == "MC":
            self.memory_clear()
        elif label == "MR":
            self.memory_recall()
        elif label == "M+":
            self.memory_add()
        elif label == "M-":
            self.memory_subtract()
        elif label == "\u221A":
            self.square_root()
        elif label == "%":
            self.percent()
        elif label == "sin":
            self.sin_func()
        elif label == "cos":
            self.cos_func()
        elif label == "log":
            self.log_func()
        else:
            self.expression += label
            self.display_var.set(self.expression)

    def clear(self):
        self.expression = ""
        self.display_var.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression)

    def clear_entry(self):
        # removes everything typed since the last operator, instead of
        # wiping the whole expression like "c" does
        last_op_index = -1
        for i in range(len(self.expression) - 2, -1, -1):
            if self.expression[i] in "+-*/":
                last_op_index = i
                break
        if last_op_index != -1:
            self.expression = self.expression[:last_op_index + 1]
        else:
            self.expression = ""
        self.display_var.set(self.expression)

    def safe_eval(self, expression):
        # only allow digits, a decimal point, basic operators, parentheses
        # and spaces through - this stops eval() from running anything
        # other than simple arithmetic
        allowed = set("0123456789.+-*/() ")
        if not expression or any(ch not in allowed for ch in expression):
            raise ValueError("Invalid expression")
        return eval(expression, {"__builtins__": {}}, {})

    def calculate(self):
        try:
            result = self.safe_eval(self.expression)
            print(f"{self.expression} = {result}")
            self.add_to_history(f"{self.expression} = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except ZeroDivisionError:
            print(f"{self.expression} -> Error: Div by 0")
            self.display_var.set("Error: Div by 0")
            self.expression = ""
        except Exception:
            print(f"{self.expression} -> Error")
            self.display_var.set("Error")
            self.expression = ""

    def square_root(self):
        try:
            value = self.safe_eval(self.expression)
            result = value ** 0.5
            print(f"sqrt({self.expression}) = {result}")
            self.add_to_history(f"sqrt({self.expression}) = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def percent(self):
        try:
            value = self.safe_eval(self.expression)
            result = value / 100
            print(f"{self.expression}% = {result}")
            self.add_to_history(f"{self.expression}% = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def sin_func(self):
        try:
            value = self.safe_eval(self.expression)
            result = math.sin(math.radians(value))
            print(f"sin({self.expression}) = {result}")
            self.add_to_history(f"sin({self.expression}) = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def cos_func(self):
        try:
            value = self.safe_eval(self.expression)
            result = math.cos(math.radians(value))
            print(f"cos({self.expression}) = {result}")
            self.add_to_history(f"cos({self.expression}) = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def log_func(self):
        try:
            value = self.safe_eval(self.expression)
            result = math.log10(value)
            print(f"log({self.expression}) = {result}")
            self.add_to_history(f"log({self.expression}) = {result}")
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def memory_clear(self):
        self.memory = 0
        print("Memory cleared")

    def memory_recall(self):
        self.expression += str(self.memory)
        self.display_var.set(self.expression)

    def memory_add(self):
        try:
            value = self.safe_eval(self.expression) if self.expression else 0
            self.memory += value
            print(f"Memory: {self.memory}")
        except Exception:
            pass

    def memory_subtract(self):
        try:
            value = self.safe_eval(self.expression) if self.expression else 0
            self.memory -= value
            print(f"Memory: {self.memory}")
        except Exception:
            pass


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
