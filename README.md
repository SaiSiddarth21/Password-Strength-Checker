# Password Strength Checker and Network Utility

A graphical Python application that helps users evaluate the strength of their passwords, check for known breaches, test internet connection, and receive security tips.

---

## 🔍 Overview

This project is a **Password Strength Checker and Network Utility** tool. It's a GUI-based application that evaluates password strength and provides helpful features to enhance password security.

---

## 🚀 Key Features

### 1. Password Strength Checking
- **Input**: User enters a password.
- **Analysis**: Evaluates password based on length, uppercase/lowercase, numbers, and special characters.
- **Scoring (via zxcvbn)**:
  - 🔴 Red – Very Weak
  - 🟠 Orange – Weak
  - 🟡 Yellow – Moderate
  - 🟢 Light Green – Strong
  - 🟢 Green – Very Strong
- **Feedback**: Offers suggestions for improvement if the password is weak.

### 2. Password Breach Check
- Uses the **"Pwned Passwords" API** to verify if the entered password has been compromised in any known data breach.

### 3. Network Connection Check
- Sends a signal to a public server (ping) to check if the internet connection is active.

### 4. Clipboard Utility
- Allows copying the password to clipboard with a single click for easy pasting.

### 5. Security Tips
- Displays general recommendations for creating and managing secure passwords.

---

## 🧑‍💻 Use Case

Ideal for:
- Individuals managing multiple accounts
- Users aiming to improve password hygiene
- Quick network check without opening terminal/command prompt

---

## 🛠 Requirements

- Python 3.x
- tkinter
- pyperclip
- requests
- zxcvbn

---

## 💡 How to Run

1. Install required packages:

```bash
pip install tkinter pyperclip requests zxcvbn
