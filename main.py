import tkinter as tk
from tkinter import ttk, messagebox

# --- Core Calculator Logic ---

def evaluate_expression(expression):
    """
    Evaluates a mathematical expression string, handling errors.
    """
    try:
        # Sanitize the input to allow only allowed characters and simple operations
        # Replace common division symbol '÷' and multiplication symbol '×' with Python operators
        safe_expression = expression.replace('×', '*').replace('÷', '/')
        
        # Use Python's built-in eval() for simple calculations. 
        # Note: eval() is generally unsafe with untrusted input, 
        # but is common for simple calculator demos like this.
        result = eval(safe_expression)
        return str(result)
    except ZeroDivisionError:
        return "Error: Div by 0"
    except Exception:
        return "Error"

# --- GUI Implementation ---

class CalculatorApp:
    def __init__(self, master):
        self.master = master
        master.title("Simple Python Calculator")
        master.resizable(False, False) # Prevent resizing the window
        master.configure(bg='#2e2e2e') # Dark background for the main window

        # Current expression being built/displayed
        self.current_expression = ""
        
        # --- Display (Entry Widget) ---
        self.display = tk.Entry(
            master, 
            width=20, 
            font=('Arial', 24), 
            bd=10, 
            relief=tk.FLAT, 
            justify='right', 
            bg='#1c1c1c', 
            fg='white', 
            insertbackground='white'
        )
        # Span the entire top row
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # --- Define Button Layout ---
        buttons = [
            ('C', 1, 0, 'operator', '#d35400'), ('/', 1, 1, 'operator', '#34495e'), ('*', 1, 2, 'operator', '#34495e'), ('DEL', 1, 3, 'operator', '#95a5a6'),
            ('7', 2, 0, 'number', '#4d4d4d'), ('8', 2, 1, 'number', '#4d4d4d'), ('9', 2, 2, 'number', '#4d4d4d'), ('-', 2, 3, 'operator', '#34495e'),
            ('4', 3, 0, 'number', '#4d4d4d'), ('5', 3, 1, 'number', '#4d4d4d'), ('6', 3, 2, 'number', '#4d4d4d'), ('+', 3, 3, 'operator', '#34495e'),
            ('1', 4, 0, 'number', '#4d4d4d'), ('2', 4, 1, 'number', '#4d4d4d'), ('3', 4, 2, 'number', '#4d4d4d'), ('=', 4, 3, 'equals', '#27ae60'),
            ('0', 5, 0, 'number', '#4d4d4d', 2), ('.', 5, 2, 'number', '#4d4d4d'), ('±', 5, 3, 'operator', '#95a5a6') # +/- button is optional
        ]

        # Use a list to hold references to the button objects (optional, but good practice)
        self.button_objects = []

        # --- Create Buttons ---
        for (text, row, col, type_name, bg_color, columnspan) in [(t[0], t[1], t[2], t[3], t[4], t[5] if len(t) == 6 else 1) for t in buttons]:
            self.create_button(text, row, col, type_name, bg_color, columnspan)

        # Map keyboard keys to button actions
        master.bind('<Key>', self.key_press)
        master.bind('<Return>', lambda event: self.button_click('=')) # Bind Enter key to equals

    def create_button(self, text, row, col, type_name, bg_color, columnspan=1):
        """Helper function to create and place buttons."""
        
        # Configure button style
        if type_name == 'equals':
            fg_color = 'white'
            active_bg = '#2ecc71'
            command = lambda: self.button_click('=')
        elif type_name == 'operator':
            fg_color = 'white'
            active_bg = '#546e7a'
            if text == 'C':
                command = lambda: self.clear_display()
            elif text == 'DEL':
                command = lambda: self.delete_last()
            elif text == '±':
                command = lambda: self.toggle_sign()
            else: # Other operators
                command = lambda: self.button_click(text)
        else: # number
            fg_color = 'white'
            active_bg = '#6e6e6e'
            command = lambda: self.button_click(text)

        # Create the button
        btn = tk.Button(
            self.master, 
            text=text, 
            padx=20, 
            pady=20, 
            font=('Arial', 18),
            bg=bg_color,
            fg=fg_color,
            activebackground=active_bg,
            activeforeground='white',
            bd=0, # No border
            relief=tk.FLAT, # Flat look
            command=command
        )
        
        # Place the button on the grid
        btn.grid(
            row=row, 
            column=col, 
            columnspan=columnspan, 
            sticky='nsew', # Fill cell
            padx=5, 
            pady=5
        )
        self.button_objects.append(btn) # Keep a reference

    def update_display(self):
        """Updates the Tkinter Entry widget with the current expression."""
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_expression)

    def button_click(self, char):
        """Handles number and operator button clicks."""
        if self.current_expression == "Error" or self.current_expression.startswith("Error"):
            self.current_expression = ""

        if char == '=':
            self.current_expression = evaluate_expression(self.current_expression)
        elif char in ['/', '*', '+', '-']:
            # Replace common symbols for display
            display_char = {'/': '÷', '*': '×', '+': '+', '-': '-'}.get(char, char)
            
            # Simple check to prevent double operators
            if self.current_expression and self.current_expression[-1] in ['÷', '×', '+', '-']:
                # Replace the last operator with the new one
                self.current_expression = self.current_expression[:-1] + display_char
            else:
                self.current_expression += display_char
        elif char == '0':
            # Prevent multiple leading zeros unless after an operator
            if self.current_expression == "0" or (self.current_expression and self.current_expression[-1] == '0' and 
                                                not any(op in self.current_expression for op in ['÷', '×', '+', '-'])):
                pass # Do nothing
            else:
                self.current_expression += char
        elif char == '.':
            # Simple check to prevent multiple decimals in the current number
            last_number = self.current_expression.split('÷')[-1].split('×')[-1].split('+')[-1].split('-')[-1]
            if '.' not in last_number:
                self.current_expression += char
        else: # Number
            self.current_expression += char

        self.update_display()

    def clear_display(self):
        """Clears the entire expression."""
        self.current_expression = ""
        self.update_display()

    def delete_last(self):
        """Deletes the last character."""
        self.current_expression = self.current_expression[:-1]
        self.update_display()

    def toggle_sign(self):
        """Toggles the sign of the last number in the expression (basic implementation)."""
        # This is a basic implementation and can be complex for full expressions.
        # For simplicity, we'll only toggle if the expression is a simple number.
        if self.current_expression and self.current_expression not in ["Error", "Error: Div by 0"]:
            try:
                # Try to evaluate the whole expression as a number
                float_val = float(self.current_expression)
                self.current_expression = str(-float_val)
            except ValueError:
                # If it's a full expression, we'll leave it for this simple version.
                pass
        self.update_display()

    def key_press(self, event):
        """Handles keyboard input."""
        key = event.char
        if key.isdigit() or key == '.':
            self.button_click(key)
        elif key in ['+', '-', '*', '/']:
            # Map keyboard operators to display operators
            display_char = {'/': '÷', '*': '×', '+': '+', '-': '-'}.get(key, key)
            self.button_click(display_char)
        elif key == '\x08': # Backspace key
            self.delete_last()
        elif key == '\r': # Enter key (already bound, but safe to include)
             self.button_click('=')


# --- Main Execution Block ---

if __name__ == '__main__':
    root = tk.Tk()
    app = CalculatorApp(root)
    # Ensure the grid rows/columns expand properly
    for i in range(1, 6): # Rows for buttons
        root.grid_rowconfigure(i, weight=1)
    for i in range(4): # Columns for buttons
        root.grid_columnconfigure(i, weight=1)
        
    root.mainloop()