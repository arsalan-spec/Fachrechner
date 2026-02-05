import math
from tkinter import *
from tkinter import messagebox


class Calculator:
    # Hauptfenster erstellen
    def __init__(self):
        self.window = Tk()
        self.window.title("Rechner")
        self.window.geometry("380x400")
        self.window.resizable(width=False, height=False)

        # 🎨 رنگ‌بندی جدید
        self.farbe = "#1E1E1E"
        self.window.configure(bg=self.farbe)

        # Variablen
        self.num1 = None
        self.operator = None
        self.display_value = StringVar()
        self.display_value.set("0")
        self.display_value.trace('w', self.update_display_size)

        self.create_sections()

    # Frames erstellen
    def create_sections(self):
        self.display_frame = Frame(self.window, width=380, height=75, bg=self.farbe)
        self.display_frame.pack(side=TOP, pady=15, fill='both')

        self.buttons_frame = Frame(self.window, width=380, height=325, bg=self.farbe)
        self.buttons_frame.pack(padx=8, fill="both", pady=10, expand=True)

        self.create_display()
        self.create_buttons()

    # Anzeige erstellen (مدرن‌تر)
    def create_display(self):
        self.display_label = Label(
            self.display_frame,
            font=("Segoe UI", 28, 'bold'),
            textvariable=self.display_value,
            bg="#111111",
            fg="#00FFCC",
            anchor="e",
            padx=15,
            relief="flat"
        )
        self.display_label.pack(ipadx=10, ipady=15, fill="both", expand=True)

    # Schriftgröße dynamisch anpassen
    def update_display_size(self, *args):
        current_text = self.display_value.get()
        text_length = len(current_text)

        if text_length <= 16:
            font_size = 28
        elif text_length <= 20:
            font_size = 24
        elif text_length <= 24:
            font_size = 20
        else:
            font_size = 17

        self.display_label.config(font=("Segoe UI", font_size, "bold"))

    # Tasten erstellen
    def create_buttons(self):
        buttons = [
            'x²', '√', 'C', '⌫',
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '.', '0', '=', '+',
        ]

        button_style = {
            'font': ('Segoe UI', 11, 'bold'),
            'cursor': 'hand2',
            'fg': 'white',
            'relief': 'flat',
            'bd': 0
        }

        row, col = 0, 0
        for button_text in buttons:

            if button_text == '=':
                button = Button(
                    self.buttons_frame,
                    text=button_text,
                    bg="#00C896",
                    activebackground="#00A97A",
                    command=self.calculate_result,
                    **button_style
                )

            elif button_text in ['+', '-', '*', '/']:
                button = Button(
                    self.buttons_frame,
                    text=button_text,
                    bg="#3A3F7D",
                    activebackground="#5056A5",
                    command=lambda op=button_text: self.set_operation(op),
                    **button_style
                )

            elif button_text in ['C', '⌫', 'x²', '√']:
                button = Button(
                    self.buttons_frame,
                    text=button_text,
                    bg="#2A2A2A",
                    activebackground="#3A3A3A",
                    command=(
                        self.clear if button_text == 'C' else
                        self.backspace if button_text == '⌫' else
                        self.power if button_text == 'x²' else
                        self.square_root
                    ),
                    **button_style
                )

            else:
                button = Button(
                    self.buttons_frame,
                    text=button_text,
                    bg="#444444",
                    activebackground="#5A5A5A",
                    command=lambda num=button_text: self.append_number(num),
                    **button_style
                )

            button.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
            col += 1
            if col == 4:
                col = 0
                row += 1

        for i in range(5):
            self.buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            self.buttons_frame.columnconfigure(i, weight=1)

    # Fehlermeldungen anzeigen
    def error(self, e):
        if e == 'error':
            messagebox.showerror("Error", "Invalid operation")
        elif e == 'division':
            messagebox.showerror("Error", "Division by zero is not allowed")
        elif e == 'number':
            messagebox.showerror("Error", "Invalid number")
        elif e == 'negative_sqrt':
            messagebox.showerror("Error", "Cannot calculate square root of negative number")

    # Zahl bestimmen
    def append_number(self, number):
        current = self.display_value.get()

        if current == "0" and number != ".":
            self.display_value.set(number)
        elif current == "0" and number == "0":
            pass
        else:
            self.display_value.set(current + number)

    # Letzte Zahl löschen
    def backspace(self):
        current = self.display_value.get()
        if len(current) > 1:
            self.display_value.set(current[:-1])
        else:
            self.display_value.set("0")

    # Quadratwurzel berechnen
    def square_root(self):
        try:
            current = float(self.display_value.get())
            if current < 0:
                self.error('negative_sqrt')
                return
            self.display_value.set(str(math.sqrt(current)))
        except:
            self.error('number')

    # Quadrat berechnen
    def power(self):
        try:
            current = float(self.display_value.get())
            self.display_value.set(str(current ** 2))
        except:
            self.error('number')

    # Operation setzen
    def set_operation(self, op):
        try:
            self.num1 = float(self.display_value.get())
            self.operator = op
            self.display_value.set("0")
        except:
            self.error('number')

    # Ergebnis berechnen
    def calculate_result(self):
        if self.num1 is None or self.operator is None:
            return
        try:
            num2 = float(self.display_value.get())

            if self.operator == '+':
                result = self.num1 + num2
            elif self.operator == '-':
                result = self.num1 - num2
            elif self.operator == '*':
                result = self.num1 * num2
            elif self.operator == '/':
                if num2 == 0:
                    self.error('division')
                    return
                result = self.num1 / num2

            self.display_value.set(str(result))
            self.num1 = None
            self.operator = None
        except:
            self.error('error')

    # Anzeige komplett entfernen
    def clear(self):
        self.display_value.set("0")
        self.num1 = None
        self.operator = None

    def run(self):
        self.window.mainloop()


# GUI starten
if __name__ == "__main__":
    calc = Calculator()
    calc.run()