import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        # Create UI
        self.create_widgets()

    def create_widgets(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#1a1a1a")
        display_frame.pack(expand=True, fill="both")

        # Input field
        input_field = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=("Arial", 24, "bold"),
            bg="#2b2b2b",
            fg="#ffffff",
            bd=0,
            justify="right",
            insertbackground="white",
        )
        input_field.pack(expand=True, fill="both", padx=10, pady=10, ipady=20)

        # Button frame
        buttons_frame = tk.Frame(self.root, bg="#1a1a1a")
        buttons_frame.pack(expand=True, fill="both")

        # Button layout
        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="],
        ]

        # Create buttons
        for i, row in enumerate(buttons):
            for j, button in enumerate(row):
                if button == "=":
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=("Arial", 20, "bold"),
                        bg="#ff9500",
                        fg="white",
                        bd=0,
                        command=lambda: self.calculate(),
                    )
                    btn.grid(
                        row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2
                    )
                elif button == "C":
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=("Arial", 20, "bold"),
                        bg="#a6a6a6",
                        fg="black",
                        bd=0,
                        command=lambda: self.clear(),
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                elif button == "⌫":
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=("Arial", 20, "bold"),
                        bg="#a6a6a6",
                        fg="black",
                        bd=0,
                        command=lambda: self.backspace(),
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                elif button in ["/", "*", "-", "+", "%"]:
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=("Arial", 20, "bold"),
                        bg="#ff9500",
                        fg="white",
                        bd=0,
                        command=lambda b=button: self.append_to_expression(b),
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                else:
                    btn = tk.Button(
                        buttons_frame,
                        text=button,
                        font=("Arial", 20, "bold"),
                        bg="#505050",
                        fg="white",
                        bd=0,
                        command=lambda b=button: self.append_to_expression(b),
                    )
                    btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)

        # Configure grid weights
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)

    def append_to_expression(self, value):
        self.expression += str(value)
        self.input_text.set(self.expression)

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            # Using eval with restricted namespace for basic arithmetic only
            # Only allow safe mathematical operations
            allowed_chars = set("0123456789+-*/.() %")
            if not all(c in allowed_chars for c in self.expression):
                raise ValueError("Invalid characters in expression")

            result = str(eval(self.expression, {"__builtins__": {}}, {}))
            self.input_text.set(result)
            self.expression = result
        except (SyntaxError, ZeroDivisionError, ValueError, NameError):
            self.input_text.set("Error")
            self.expression = ""


if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
