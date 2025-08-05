import tkinter as tk
from tkinter import *
from tkinter import messagebox 
import re
import subprocess
import pkg_resources
import pyperclip
import requests
import hashlib
import zxcvbn
import platform

# Check and install required packages
required_packages = ['zxcvbn', 'pyperclip', 'requests']
for package in required_packages:
    try:
        pkg_resources.get_distribution(package)
    except pkg_resources.DistributionNotFound:
        print(f"{package} is not installed. Installing...")
        subprocess.check_call(['pip', 'install', package])

# Initialize main window
root = tk.Tk()
root.geometry("1020x1300")
bg = PhotoImage(file="bg1.png")
label1 = Label(root, image=bg)
label1.place(x=0, y=0)
password1 = tk.StringVar()
password_visibility = tk.BooleanVar()

# Password history (for simplicity, stored in-memory)
password_history = []

# GUI elements
w = Label(root, text='Enter your password', height=3, width=20, font=("calibre", 16, "bold"), bg="light blue")
w.pack(pady=20)

n = tk.Entry(root, font=('calibre', 15, 'normal'), textvariable=password1, bg="light blue", fg="black", bd=20, show='*')
n.pack(pady=20)

def toggle_password_visibility():
    if password_visibility.get():
        n.config(show='')
    else:
        n.config(show='*')

def check_breach(password):
    sha1_password = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    if suffix in response.text:
        return True
    return False

def password_strength_checker():
    output.delete(1.0, tk.END)
    outsource.delete(1.0, tk.END)
    password = password1.get()
    p = ''
    if password in password_history:
        p = 'This password has been used before. Please choose a different password.\n'
        output.config(fg="red")
    else:
        if len(password) > 8:
            if re.search(r'[A-Z]', password) and re.search(r'\d', password) and re.search(r'[!@#$%^&*(){}:;"<>,.?/]', password):
                p = 'The password is Strong\n'
                output.config(fg="green")
            else:
                output.config(fg="red")
                if not re.search(r'[A-Z]', password):
                    p += '-> The password should be a combination of small and capital letters\n'
                if not re.search(r'[!@#$%^&*(){}:;"<>,.?/]', password):
                    p += '-> The password should have some special characters\n'
                if not re.search(r'\d', password):
                    p += '-> The password should have numbers in it\n'
        else:
            p = 'The password length should be more than 8\n'
            output.config(fg="red")
        
        if check_breach(password):
            p += 'This password has been found in a data breach. Please choose a different password.\n'
            output.config(fg="red")
        
        output.insert(END, p)
        result = zxcvbn.zxcvbn(password)
        
        strength = result['score']
        suggestions = result['feedback']['suggestions']
        
        # Color mapping for strength meter
        meter_color = ["red", "orange", "yellow", "lightgreen", "green"][strength]
        strength_meter.config(bg=meter_color)
        strength_meter_label.config(text=f"Strength: {strength}/4")
        
        # Display suggestions
        outsource.insert(END, f"Suggestions:\n")
        for suggestion in suggestions:
            outsource.insert(END, f"- {suggestion}\n")
        
        # Save password to history if it's strong enough
        if strength >= 3:
            password_history.append(password)

def clear_output():
    output.delete(1.0, tk.END)
    outsource.delete(1.0, tk.END)
    subprocess_output.delete(1.0, tk.END)
    strength_meter.config(bg="white")
    strength_meter_label.config(text="")
    password1.set("")  # Clear password entry field

def copy_to_clipboard():
    password = password1.get()
    pyperclip.copy(password)
    messagebox.showinfo("Copied", "Password copied to clipboard")

def show_security_tips():
    tips = """
    Security Tips for Strong Passwords:
    - Use a mix of letters, numbers, and special characters.
    - Avoid common words and easily guessable information.
    - Use a password manager to generate and store unique passwords.
    - Regularly update your passwords and don't reuse them across sites.
    - Enable two-factor authentication (2FA) where possible.
    """
    messagebox.showinfo("Security Tips", tips)

def run_subprocess_command():
    try:
        result = subprocess.check_output(['netstat', '-an'], text=True)
        subprocess_output.delete(1.0, tk.END)
        subprocess_output.insert(END, result)
    except subprocess.CalledProcessError as e:
        subprocess_output.delete(1.0, tk.END)
        subprocess_output.insert(END, f"Error: {e}\n")
    except Exception as e:
        subprocess_output.delete(1.0, tk.END)
        subprocess_output.insert(END, f"An unexpected error occurred: {e}\n")

result_label = tk.Label(root, text="", font=("calibre", 15, "bold"), bg="light blue")
result_label.pack(pady=10)

def check_network_connection():
    try:
        # Determine the operating system
        if platform.system() == "Windows":
            # Use 'ping' command for Windows
            subprocess.check_output(['ping', '8.8.8.8', '-n', '1'], text=True)
        else:
            # Use 'ping' command for Unix-based systems (Linux/macOS)
            subprocess.check_output(['ping', '-c', '1', '8.8.8.8'], text=True)
        
        # If ping command is successful, update the label to show active connection
        result_label.config(text="Network Connection: Active")
    except subprocess.CalledProcessError:
        # If ping fails, update the label to show inactive connection
        result_label.config(text="Network Connection: Inactive")
    except Exception as e:
        # Handle unexpected errors
        result_label.config(text=f"Error: {e}")



# GUI elements
toggle_button = tk.Checkbutton(root, text="Show Password", variable=password_visibility, onvalue=True, offvalue=False, command=toggle_password_visibility)
toggle_button.pack()

button = tk.Button(root, 
                   text="Submit", 
                   command=password_strength_checker,
                   activebackground="blue", 
                   activeforeground="white",
                   anchor="center",
                   bd=3,
                   bg="light blue",
                   cursor="hand2",
                   disabledforeground="gray",
                   fg="black",
                   font=("ALGERIAN", 10),
                   height=2,
                   highlightbackground="black",
                   highlightcolor="green",
                   highlightthickness=2,
                   justify="center",
                   overrelief="raised",
                   padx=10,
                   pady=5,
                   width=15,
                   wraplength=100)
button.pack()

clear_button = tk.Button(root, 
                         text="Clear", 
                         command=clear_output,
                         activebackground="blue", 
                         activeforeground="white",
                         anchor="center",
                         bd=3,
                         bg="light blue",
                         cursor="hand2",
                         disabledforeground="gray",
                         fg="black",
                         font=("ALGERIAN", 10),
                         height=2,
                         highlightbackground="black",
                         highlightcolor="green",
                         highlightthickness=2,
                         justify="center",
                         overrelief="raised",
                         padx=10,
                         pady=5,
                         width=15,
                         wraplength=100)
clear_button.pack(pady=10)

copy_button = tk.Button(root, 
                        text="Copy to Clipboard", 
                        command=copy_to_clipboard,
                        activebackground="blue", 
                        activeforeground="white",
                        anchor="center",
                        bd=3,
                        bg="light blue",
                        cursor="hand2",
                        disabledforeground="gray",
                        fg="black",
                        font=("ALGERIAN", 10),
                        height=2,
                        highlightbackground="black",
                        highlightcolor="green",
                        highlightthickness=2,
                        justify="center",
                        overrelief="raised",
                        padx=10,
                        pady=5,
                        width=15,
                        wraplength=100)
copy_button.pack(pady=10)

tips_button = tk.Button(root, 
                        text="Security Tips", 
                        command=show_security_tips,
                        activebackground="blue", 
                        activeforeground="white",
                        anchor="center",
                        bd=3,
                        bg="light blue",
                        cursor="hand2",
                        disabledforeground="gray",
                        fg="black",
                        font=("ALGERIAN", 10),
                        height=2,
                        highlightbackground="black",
                        highlightcolor="green",
                        highlightthickness=2,
                        justify="center",
                        overrelief="raised",
                        padx=10,
                        pady=5,
                        width=15,
                        wraplength=100)
tips_button.pack(pady=10)

network_check_button = tk.Button(root, 
                                text="Check Network Connection", 
                                command=check_network_connection,
                                activebackground="blue", 
                                activeforeground="white",
                                anchor="center",
                                bd=3,
                                bg="light blue",
                                cursor="hand2",
                                disabledforeground="gray",
                                fg="black",
                                font=("ALGERIAN", 10),
                                height=2,
                                highlightbackground="black",
                                highlightcolor="green",
                                highlightthickness=2,
                                justify="center",
                                overrelief="raised",
                                padx=10,
                                pady=5,
                                width=25,
                                wraplength=200)
network_check_button.pack(pady=10)

output = Text(root, height=10, width=40, bg="light blue", fg="black", font="ALGERIAN")
output.pack(pady=10)
scrollbar = Scrollbar(root, command=output.yview)
scrollbar.pack(side=RIGHT, fill=Y)
output.config(yscrollcommand=scrollbar.set)

outsource = Text(root, height=10, width=40, bg="light blue", fg="black", font="ALGERIAN")
outsource.pack(pady=10)

subprocess_output = Text(root, height=10, width=40, bg="light blue", fg="black", font="ALGERIAN")
subprocess_output.pack(pady=10)

strength_meter = Label(root, text="Strength Meter", bg="white", width=20, height=2)
strength_meter.pack(pady=10)
strength_meter_label = Label(root, text="", bg="white", font=("calibre", 14, "bold"))
strength_meter_label.pack(pady=10)

root.mainloop()

