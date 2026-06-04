import tkinter as tk
from tkinter import ttk, messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("320x450")
        self.root.resizable(False, False)
        self.expression = ""
        self.display_var = tk.StringVar(value="0")
        self.create_widgets()
        self.bind_keys()
    def create_widgets(self):
        display_frame = ttk.Frame(self.root)
        display_frame.pack(pady=10, padx=10, fill=tk.BOTH)
        display = ttk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=('Arial', 20),
            justify='right',
            state='readonly'
        )
        display.pack(fill=tk.BOTH, ipady=10)
        buttons_frame = ttk.Frame(self.root)
        buttons_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        buttons = [
            ('C', 0, 0), ('±', 0, 1), ('%', 0, 2), ('÷', 0, 3),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('×', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('+', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('√', 4, 3)
        ]
        for btn_text, row, col in buttons:
            if btn_text == '=':
                btn = tk.Button(
                    buttons_frame, text=btn_text, font=('Arial', 14, 'bold'),
                    bg='#876c99', fg='white', command=self.calculate
                )
            elif btn_text in ('C', '±', '%', '√'):
                btn = tk.Button(
                    buttons_frame, text=btn_text, font=('Arial', 12),
                    bg='#f0f0f0', command=lambda x=btn_text: self.special_operation(x)
                )
            elif btn_text in ('÷', '×', '-', '+'):
                btn = tk.Button(
                    buttons_frame, text=btn_text, font=('Arial', 14, 'bold'),
                    bg='#c7b4cb', fg='white', command=lambda x=btn_text: self.append_operator(x)
                )
            else:
                btn = tk.Button(
                    buttons_frame, text=btn_text, font=('Arial', 12),
                    command=lambda x=btn_text: self.append_number(x)
                )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky='nsew')

        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
    def append_number(self, value):
        current = self.display_var.get()

        if current == "0" and value != '.':
            self.expression = value
        else:
            self.expression = current + value
        self.display_var.set(self.expression)
    def append_operator(self, operator):
        current = self.display_var.get()
        if current and current[-1] in '+-×÷':
            self.expression = current[:-1] + self.get_operator_symbol(operator)
        else:
            self.expression = current + self.get_operator_symbol(operator)
        self.display_var.set(self.expression)
    def get_operator_symbol(self, operator):
        symbols = {'+': '+', '-': '-', '×': '*', '÷': '/'}
        return symbols.get(operator, operator)
    def calculate(self):
        try:
            expression = self.display_var.get()
            expression = expression.replace('×', '*')
            expression = expression.replace('÷', '/')
            result = eval(expression)
            if isinstance(result, float):
                result = round(result, 10)
                if result.is_integer():
                    result = int(result)
            self.display_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль!")
            self.clear()
        except Exception:
            messagebox.showerror("Ошибка", "Неверное выражение!")
            self.clear()
    def special_operation(self, operation):
        current = self.display_var.get()
        try:
            if operation == 'C':
                self.clear()
            elif operation == '±':
                result = -float(current)
                self.display_var.set(str(int(result) if result.is_integer() else result))
                self.expression = str(result)
            elif operation == '%':
                result = float(current) / 100
                self.display_var.set(str(result))
                self.expression = str(result)
            elif operation == '√':
                if float(current) >= 0:
                    result = math.sqrt(float(current))
                    self.display_var.set(str(int(result) if result.is_integer() else result))
                    self.expression = str(result)
                else:
                    messagebox.showerror("Ошибка", "Квадратный корень из отрицательного числа!")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверное значение!")
            self.clear()

    def clear(self):
        self.expression = ""
        self.display_var.set("0")

    def bind_keys(self):
        self.root.bind('<Key>', self.key_press)

    def key_press(self, event):
        key = event.char

        if key.isdigit() or key == '.':
            self.append_number(key)
        elif key in '+-*/':
            if key == '*':
                self.append_operator('×')
            elif key == '/':
                self.append_operator('÷')
            else:
                self.append_operator(key)
        elif key == '\r':
            self.calculate()
        elif key == '\x08':
            current = self.display_var.get()
            if len(current) > 1:
                self.expression = current[:-1]
                self.display_var.set(self.expression)
            else:
                self.clear()
        elif key == 'c' or key == 'C':
            self.clear()
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
