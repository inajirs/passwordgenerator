import tkinter as tk
import random
import string


#Function to generate password
def gen_pas():
    length = pass_len_slider.get()
    include_symbols = var_symbols.get()
    include_numbers = var_numbers.get()

    #Base characters
    characters = string.ascii_letters

    #Add symbols if selected
    if include_symbols:
        characters += string.punctuation

    #Add numbers if selected
    if include_numbers:
        characters += string.digits

    #Generate password
    password = ''.join(
        random.choice(characters)
        for _ in range(length) # _ is dummy
    )

    #Display password
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)


#Main Window
window = tk.Tk()
window.title("Password Generator")
window.geometry("700x800")
window.configure(bg="#5c0000")

#Title
title_label = tk.Label(
    window,
    text="Password Generator",
    font=("Arial", 28, "bold"),
    bg="#5c0000",
    fg="white"
)
title_label.pack(pady=20) #Pady- vertical space, padx-horizontal space

#Password Length Label
label_length = tk.Label(
    window,
    text="Password Length:",
    font=("Arial", 18, "bold"),
    bg="#5c0000",
    fg="white"
)
label_length.pack(pady=10) #w/o pack label exists but wont appear 

#Slider
pass_len_slider = tk.Scale(
    window,
    from_=8,
    to=30,
    orient="horizontal",
    length=600,
    bg="black",
    fg="white",
    troughcolor="#d98cb3",
    font=("Arial", 16),
    highlightthickness=0
)

pass_len_slider.set(15)
pass_len_slider.pack(pady=20)

#checkbox Variables
var_symbols = tk.BooleanVar()
var_numbers = tk.BooleanVar()

#Include Symbols Checkbox
check_symbols = tk.Checkbutton(
    window,
    text="Include Symbols",
    variable=var_symbols,
    bg="#994444",
    fg="white",
    activeforeground="white",
    selectcolor="#4b4444",
    font=("Arial", 14)
)
check_symbols.pack(pady=10)

#Include Numbers Checkbox
check_numbers = tk.Checkbutton(
    window,
    text="Include Numbers",
    variable=var_numbers,
    bg="#994444",
    fg="white",
    activebackground="#5c0000",
    activeforeground="white",
    selectcolor="#5c0000",
    font=("Arial", 14)
)
check_numbers.pack(pady=10)

# Generate Password Button
generate_button = tk.Button(
    window,
    text="Generate Password",
    command=gen_pas,
    font=("Arial", 16, "bold"),
    bg="white",
    fg="black",
    width=20,
    height=2
)
generate_button.pack(pady=30)

#Generated Password Label
label_password = tk.Label(
    window,
    text="Generated Password:",
    font=("Arial", 18, "bold"),
    bg="#5c0000",
    fg="white"
)
label_password.pack(pady=10)

#Password Display Entry
entry_password = tk.Entry(
    window,
    font=("Arial", 18),
    width=30,
    justify="center"
)
entry_password.pack(pady=20)

window.mainloop()