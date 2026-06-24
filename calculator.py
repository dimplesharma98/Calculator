import tkinter as tk

class AestheticCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("340x510")
        self.root.configure(bg="#FDFBF7") # Creamy Background
        self.root.resizable(False, False)

        self.expression = ""

        # --- DISPLAY SCREEN ---
        self.display_frame = tk.Frame(self.root, bg="#FDFBF7")
        self.display_frame.pack(expand=True, fill="both", padx=20, pady=(30, 10))

        self.result_var = tk.StringVar(value="0")
        self.display_label = tk.Label(
            self.display_frame, textvariable=self.result_var, font=("Helvetica", 40, "bold"),
            bg="#FDFBF7", fg="#2C2C2E", anchor="e", justify="right"
        )
        self.display_label.pack(expand=True, fill="x", side="bottom")

        # --- BUTTONS FRAME ---
        self.buttons_frame = tk.Frame(self.root, bg="#FDFBF7")
        self.buttons_frame.pack(expand=True, fill="both", padx=12, pady=(0, 20))

        for i in range(5):
            self.buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            self.buttons_frame.columnconfigure(i, weight=1)

        self.create_buttons()

    def create_buttons(self):
        # Layout Definition: (Text, Background Color, Text Color)
        button_layout = [
            ('C', '#007AFF', '#FFFFFF'), ('(', '#E5D9F2', '#333333'), (')', '#E5D9F2', '#333333'), ('/', '#FF9F0A', '#FFFFFF'),
            ('7', '#E5D9F2', '#333333'), ('8', '#E5D9F2', '#333333'), ('9', '#E5D9F2', '#333333'), ('*', '#FF9F0A', '#FFFFFF'),
            ('4', '#E5D9F2', '#333333'), ('5', '#E5D9F2', '#333333'), ('6', '#E5D9F2', '#333333'), ('-', '#FF9F0A', '#FFFFFF'),
            ('1', '#E5D9F2', '#333333'), ('2', '#E5D9F2', '#333333'), ('3', '#E5D9F2', '#333333'), ('+', '#FF9F0A', '#FFFFFF'),
            ('0', '#E5D9F2', '#333333'), ('.', '#E5D9F2', '#333333'), ('=', '#FF9F0A', '#FFFFFF')
        ]

        row, col = 0, 0
        for char, bg_color, fg_color in button_layout:
            btn = tk.Button(
                self.buttons_frame, text=char, font=("Helvetica", 20, "bold"),
                bg=bg_color, fg=fg_color, activebackground=self.get_active_color(bg_color),
                activeforeground=fg_color, bd=0, relief="flat", highlightthickness=0,
                command=lambda x=char: self.on_click(x)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

    def get_active_color(self, color):
        # Click karne par halka dark effect
        if color == '#FF9F0A': return '#E08B06' # Darker Orange
        if color == '#007AFF': return '#0062CC' # Darker Blue
        if color == '#E5D9F2': return '#D1C4E9' # Darker Purple
        return '#E5E5E5'

    def on_click(self, char):
        if char == 'C':
            self.expression = ""
            self.result_var.set("0")
        elif char == '=':
            try:
                result = str(eval(self.expression))
                if result.endswith('.0'):
                    result = result[:-2]
                self.result_var.set(result)
                self.expression = result
            except:
                self.result_var.set("Error")
                self.expression = ""
        else:
            if self.result_var.get() == "Error" or self.result_var.get() == "0":
                if char not in ['+', '-', '*', '/']:
                    self.expression = ""
            
            self.expression += str(char)
            display_text = self.expression.replace('*', '×').replace('/', '÷')
            self.result_var.set(display_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = AestheticCalculator(root)
    root.mainloop()