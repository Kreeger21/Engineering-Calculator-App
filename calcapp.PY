import tkinter as tk 

from tkinter import messagebox 

import math 

 

class CalculatorApp: 

    def __init__(self): 

        self.regulator_sizes = { 

            1: {"kva": 76.2, "amp": 100}, 

            2: {"kva": 114.3, "amp": 150}, 

            3: {"kva": 167, "amp": 219}, 

            4: {"kva": 250, "amp": 328}, 

            5: {"kva": 333, "amp": 438}, 

            6: {"kva": 417, "amp": 548}, 

            7: {"kva": 500, "amp": 656}, 

            8: {"kva": 635, "amp": 833} 

        } 

        self.regulation_steps = { 

            1: {"step": "10% (R16/L16)", "percent": 100}, 

            2: {"step": "8.75% (R14/L14)", "percent": 110}, 

            3: {"step": "7.5% (R12/L12)", "percent": 120}, 

            4: {"step": "6.25% (R10/L10)", "percent": 135}, 

            5: {"step": "5.0% (R8/L8) or less", "percent": 160} 

        } 

 

    def calculate_regulator_loading(self, regulator_index, regulation_step_index): 

        regulator = self.regulator_sizes.get(regulator_index) 

        regulation_step = self.regulation_steps.get(regulation_step_index) 

 

        if regulator is not None and regulation_step is not None: 

            amp = regulator["amp"] 

            current_percent = regulation_step["percent"] / 100 

            loading_capacity = amp * current_percent 

            return loading_capacity 

        else: 

            return "Invalid selection" 

 

    def calculate_power_triangle(self, input_data1, value1, input_data2, value2): 

        result = {} 

     

        if input_data1 == "VA": 

            result["VA"] = value1 

            if input_data2 == "PF": 

                result["PF"] = value2 

            elif input_data2 == "W": 

                result["W"] = value2 

            elif input_data2 == "VAR": 

                result["VAR"] = value2 

        elif input_data1 == "VAR": 

            result["VAR"] = value1 

            if input_data2 == "PF": 

                result["PF"] = value2 

            elif input_data2 == "W": 

                result["W"] = value2 

            elif input_data2 == "VA": 

                result["VA"] = value2 

        elif input_data1 == "W": 

            result["W"] = value1 

            if input_data2 == "PF": 

                result["PF"] = value2 

            elif input_data2 == "VAR": 

                result["VAR"] = value2 

            elif input_data2 == "VA": 

                result["VA"] = value2 

        elif input_data1 == "PF": 

            result["PF"] = value1 

            if input_data2 == "W": 

                result["W"] = value2 

            elif input_data2 == "VAR": 

                result["VAR"] = value2 

            elif input_data2 == "VA": 

                result["VA"] = value2 

     

        try: 

            if "PF" in result and "W" in result: 

                result["VA"] = result["W"] / result["PF"] 

                result["VAR"] = math.sqrt(result["VA"]**2 - result["W"]**2) 

            elif "PF" in result and "VAR" in result: 

                result["VA"] = result["VAR"] / math.sqrt(1 - result["PF"]**2) 

                result["W"] = result["VA"] * result["PF"] 

            elif "PF" in result and "VA" in result: 

                result["W"] = result["VA"] * result["PF"] 

                result["VAR"] = math.sqrt(result["VA"]**2 - result["W"]**2) 

            elif "W" in result and "VAR" in result: 

                result["VA"] = math.sqrt((result["VAR"] / result["W"])**2 + 1) 

                result["PF"] = result["W"] / result["VA"] 

            elif "W" in result and "VA" in result: 

                result["PF"] = result["W"] / result["VA"] 

                result["VAR"] = math.sqrt(result["VA"]**2 - result["W"]**2) 

            elif "VAR" in result and "VA" in result: 

                result["PF"] = math.sqrt(1 - (result["VAR"] / result["VA"])**2) 

                result["W"] = result["VA"] * result["PF"] 

        except ValueError: 

            # Handle domain errors gracefully 

            result = {"VA": "N/A", "VAR": "N/A", "W": "N/A", "PF": "N/A"} 

     

        result = {key: round(val, 2) if val != "N/A" else val for key, val in result.items()} 

        return result 

    def calculate_imbalance(self, imbalance_type, *values): 

        """ 

        Calculate imbalance based on voltage or current values for phases A, B, and C. 

     

        Parameters: 

        - imbalance_type (str): The type of imbalance (Voltage or Current). 

        - values (float): Values for phases A, B, and C. 

     

        Returns: 

        - float: The calculated imbalance percentage. 

        """ 

        if imbalance_type.lower() == "voltage": 

            voltage_a, voltage_b, voltage_c = values 

            avg_voltage = (voltage_a + voltage_b + voltage_c) / 3 

            max_voltage = max(voltage_a, voltage_b, voltage_c) 

            imbalance_percentage = ((max_voltage - avg_voltage) / avg_voltage) * 100 

        elif imbalance_type.lower() == "current": 

            current_a, current_b, current_c = values 

            avg_current = (current_a + current_b + current_c) / 3 

            max_current = max(current_a, current_b, current_c) 

            imbalance_percentage = ((max_current - avg_current) / avg_current) * 100 

        else: 

            return "Invalid imbalance type" 

         

        imbalance_percentage = round(imbalance_percentage, 2) 

        return imbalance_percentage 

 

 

 

 

def close_app(): 

    if messagebox.askokcancel("Quit", "Do you want to quit?"): 

        root.destroy() 

         

 

 

def submit_formula(): 

    print("Submit formula button pressed") 

     

    # Hide the welcome label and change its text to display the selected formula 

    selected_option = var.get() 

    new_message = f"{selected_option}" 

     

    # Change the label text to the selected formula name 

    label.config(text=new_message) 

    print(f"Changed welcome label text to: {new_message}") 

     

    # Clear any existing widgets from the frame 

    for widget in frame.winfo_children(): 

        widget.grid_remove() 

     

    # Calculate the starting row for the new widgets 

    starting_row = 2  # Adjust this row index as needed 

     

    # Display relevant widgets based on the selected option 

    if selected_option == "Calculate Regulator Loading": 

        # Show the input fields for regulator loading 

        regulator_label.grid(row=starting_row, column=0) 

        regulator_menu.grid(row=starting_row, column=1) 

        regulation_label.grid(row=starting_row + 1, column=0) 

        regulation_menu.grid(row=starting_row + 1, column=1) 

        submit_regulator.grid(row=starting_row + 2, columnspan=2, pady=10) 

    elif selected_option == "Power Triangle Solver": 

        # Show the input fields for power triangle solver 

        input1_label.grid(row=starting_row, column=0) 

        input1_menu.grid(row=starting_row, column=1) 

        value1_label.grid(row=starting_row + 1, column=0) 

        value1_entry.grid(row=starting_row + 1, column=1) 

        input2_label.grid(row=starting_row + 2, column=0) 

        input2_menu.grid(row=starting_row + 2, column=1) 

        value2_label.grid(row=starting_row + 3, column=0) 

        value2_entry.grid(row=starting_row + 3, column=1) 

        submit_power_triangle.grid(row=starting_row + 4, columnspan=2, pady=10) 

    elif selected_option == "Imbalance Solver": 

        # Show the input fields for imbalance solver 

        imbalance_label.grid(row=starting_row, column=0) 

        imbalance_menu.grid(row=starting_row, column=1) 

        current_a_label.grid(row=starting_row + 1, column=0) 

        current_a_entry.grid(row=starting_row + 1, column=1) 

        current_b_label.grid(row=starting_row + 2, column=0) 

        current_b_entry.grid(row=starting_row + 2, column=1) 

        current_c_label.grid(row=starting_row + 3, column=0) 

        current_c_entry.grid(row=starting_row + 3, column=1) 

        submit_imbalance.grid(row=starting_row + 4, columnspan=2, pady=10) 

 

 

 

def submit_regulator_loading(): 

    regulator_index = int(regulator_var.get().split(':')[0]) 

    regulation_step_index = int(regulation_var.get().split(':')[0]) 

    loading_capacity = app.calculate_regulator_loading(regulator_index, regulation_step_index) 

    result_label.config(text=f"Regulator Loading Capacity: {loading_capacity}") 

 

def submit_power_triangle_solver(): 

    input_data1 = input1_var.get() 

    value1 = float(value1_entry.get()) 

    input_data2 = input2_var.get() 

    value2 = float(value2_entry.get()) 

    result = app.calculate_power_triangle(input_data1, value1, input_data2, value2) 

    result_label.config(text=f"Power Triangle Values: {result}") 

     

 

 

 

 

     

def submit_imbalance_solver(): 

    imbalance_type = imbalance_var.get() 

     

    if imbalance_type.lower() == "voltage": 

        current_a_str = current_a_entry.get().strip() 

        current_b_str = current_b_entry.get().strip() 

        current_c_str = current_c_entry.get().strip() 

         

        if current_a_str and current_b_str and current_c_str: 

            try: 

                current_a = float(current_a_str) 

                current_b = float(current_b_str) 

                current_c = float(current_c_str) 

                result = app.calculate_imbalance(imbalance_type, current_a, current_b, current_c) 

                result_label.config(text=f"Imbalance Percentage: {result}% Volts") 

            except ValueError: 

                messagebox.showerror("Error", "Invalid input for voltage. Please enter valid numerical values.") 

        else: 

            messagebox.showerror("Error", "Please fill in all voltage values.") 

    elif imbalance_type.lower() == "current": 

        current_a_str = current_a_entry.get().strip() 

        current_b_str = current_b_entry.get().strip() 

        current_c_str = current_c_entry.get().strip() 

         

        if current_a_str and current_b_str and current_c_str: 

            try: 

                current_a = float(current_a_str) 

                current_b = float(current_b_str) 

                current_c = float(current_c_str) 

                result = app.calculate_imbalance(imbalance_type, current_a, current_b, current_c) 

                result_label.config(text=f"Imbalance Percentage: {result}% Amps") 

            except ValueError: 

                messagebox.showerror("Error", "Invalid input for current. Please enter valid numerical values.") 

        else: 

            messagebox.showerror("Error", "Please fill in all current values.") 

    else: 

        messagebox.showerror("Error", "Invalid imbalance type.") 

 

 

 

 

 

 

 

# GUI Design 

root = tk.Tk() 

root.title("Calculator App") 

screen_width = root.winfo_screenwidth() 

screen_height = root.winfo_screenheight() 

middle_x = screen_width // 2 

middle_y = screen_height // 2 

root.geometry(f"{screen_width}x{screen_height}+0+0") 

 

custom_font = ("Helvetica", 24) 

label = tk.Label(root, text="Welcome to the Calculator App", font=custom_font) 

label.place(x=middle_x, y=50, anchor="center") 

 

frame = tk.Frame(root) 

frame.place(x=middle_x, y=200, anchor="center")  # Adjusted y position for frame 

 

 

# Dropdown menu for selecting formula 

calc_options = ["Calculate Regulator Loading", "Power Triangle Solver", "Imbalance Solver"] 

var = tk.StringVar(root) 

var.set(calc_options[0]) 

 

dropdown_menu = tk.OptionMenu(frame, var, *calc_options) 

dropdown_menu.grid(row=0, column=0) 

 

# Submit button for formula selection 

submit_formula_button = tk.Button(frame, text="Submit", command=submit_formula) 

submit_formula_button.grid(row=0, column=1, padx=10) 

 

# Dropdown menus for Regulator Size and Regulation Step (initially hidden) 

app = CalculatorApp() 

regulator_label = tk.Label(frame, text="Regulator Size:") 

regulator_var = tk.StringVar(root) 

regulator_menu = tk.OptionMenu(frame, regulator_var, *["{}: {}".format(k, v) for k, v in app.regulator_sizes.items()]) 

regulation_label = tk.Label(frame, text="Regulation Step:") 

regulation_var = tk.StringVar(root) 

regulation_menu = tk.OptionMenu(frame, regulation_var, *["{}: {}".format(k, v) for k, v in app.regulation_steps.items()]) 

 

# Submit button for regulator loading 

submit_regulator = tk.Button(frame, text="Submit", command=submit_regulator_loading) 

 

# Dropdown menu and entry for Power Triangle Solver (initially hidden) 

input1_label = tk.Label(frame, text="Input Data 1:") 

input1_var = tk.StringVar(root) 

input1_menu = tk.OptionMenu(frame, input1_var, "VA", "VAR", "W", "PF") 

value1_label = tk.Label(frame, text="Value 1:") 

value1_entry = tk.Entry(frame) 

 

input2_label = tk.Label(frame, text="Input Data 2:") 

input2_var = tk.StringVar(root) 

input2_menu = tk.OptionMenu(frame, input2_var, "VA", "VAR", "W", "PF") 

value2_label = tk.Label(frame, text="Value 2:") 

value2_entry = tk.Entry(frame) 

 

# Submit button for power triangle solver 

submit_power_triangle = tk.Button(frame, text="Submit", command=submit_power_triangle_solver) 

 

# Result label 

result_label = tk.Label(root, text="", font=custom_font) 

result_label.place(x=middle_x, y=middle_y, anchor="center") 

 

# Dropdown menu and entry for Imbalance Solver (initially hidden) 

imbalance_label = tk.Label(frame, text="Imbalance Type:") 

imbalance_var = tk.StringVar(root) 

imbalance_menu = tk.OptionMenu(frame, imbalance_var, "Voltage", "Current") 

current_a_label = tk.Label(frame, text="Amps/Volts for Phase A:") 

current_a_entry = tk.Entry(frame) 

current_b_label = tk.Label(frame, text="Amps/Volts for Phase B:") 

current_b_entry = tk.Entry(frame) 

current_c_label = tk.Label(frame, text="Amps/Volts for Phase C:") 

current_c_entry = tk.Entry(frame) 

 

# Submit button for imbalance solver 

submit_imbalance = tk.Button(frame, text="Submit", command=submit_imbalance_solver) 

 

 

 

# Exit button 

exit_button = tk.Button(root, text="Exit", command=close_app) 

exit_button.place(x=middle_x, y=screen_height - 150, anchor="center") 

 

def restart_app(): 

    # Reset the application to the initial state 

    label.config(text="Welcome to the Calculator App") 

 

    # Clear any existing widgets from the frame 

    for widget in frame.winfo_children(): 

        widget.grid_remove() 

     

    # Clear the result label 

    result_label.config(text="")  # Clear the result label 

     

    # Reset the dropdown menu to the first option 

    var.set(calc_options[0]) 

     

    # Redisplay the formula selection dropdown and submit button 

    dropdown_menu.grid(row=0, column=0) 

    submit_formula_button.grid(row=0, column=1, padx=10) 

 

     

# Create the restart button 

restart_button = tk.Button(root, text="Restart", command=restart_app) 

restart_button.place(x=middle_x, y=screen_height - 250, anchor="center") 

 

 

root.mainloop() 

