import tkinter as tk
from tkinter import PhotoImage, messagebox
import base64

# Ana pencere
pencere = tk.Tk()
pencere.title("SECRET")
pencere.geometry("400x800")
pencere.config(padx=20, pady=20)

# Logo resmi (PNG ya da GIF olmalı)
try:
    logo = PhotoImage(file="logo.png")
    logo = logo.subsample(3, 3)
    pencere.iconphoto(False, logo)
    etiket = tk.Label(pencere, image=logo)
    etiket.pack(pady=30)
except Exception:
    pass

# Title alanı
my_label = tk.Label(text="Enter your title", font=("Arial", 15, "italic"))
my_label.pack(pady=3, padx=3)

my_entry = tk.Entry(pencere, font=("Arial", 15, "italic"), bd=2, width=25)
my_entry.pack(pady=3, padx=3)

# Secret text
my_label1 = tk.Label(text="Enter your Secret", font=("Arial", 15, "italic"))
my_label1.pack(pady=10, padx=10)

text = tk.Text(width=30, height=15)
text.config(padx=20, pady=20)
text.pack()

# Master key
my_label2 = tk.Label(text="Enter master key", font=("Arial", 15, "italic"))
my_label2.pack(pady=3, padx=3)

my_entry1 = tk.Entry(pencere, font=("Arial", 15, "italic"), bd=2, width=25, show="*")
my_entry1.pack(pady=3, padx=3)


# Şifreleme fonksiyonu (base64 + key)
def encrypt_message(message, key):
    key_bytes = key.encode()
    message_bytes = message.encode()
    encoded = base64.b64encode(key_bytes + b":" + message_bytes)
    return encoded.decode()


# Decrypt fonksiyonu
def decrypt_message(encoded_message, key):
    try:
        decoded = base64.b64decode(encoded_message.encode()).decode()
        stored_key, secret = decoded.split(":", 1)
        if stored_key == key:
            return secret
        else:
            return "Wrong key!"
    except Exception:
        return "Invalid data or wrong key!"


# Save & Encrypt
def save_encrypt():
    filename = my_entry.get()
    secret_text = text.get("1.0", tk.END).strip()
    key = my_entry1.get().strip()

    if not filename or not secret_text or not key:
        messagebox.showwarning("Warning", "Fill in all fields!")
        return

    encrypted = encrypt_message(secret_text, key)
    with open(filename + ".secret", "w") as f:
        f.write(encrypted)

    messagebox.showinfo("Success", "Encrypted and saved!")


# Decrypt
def decrypt_file():
    filename = my_entry.get()
    key = my_entry1.get().strip()

    try:
        with open(filename + ".secret", "r") as f:
            encrypted = f.read()
        decrypted = decrypt_message(encrypted, key)
        text.delete("1.0", tk.END)
        text.insert(tk.END, decrypted)
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")


# Butonlar
button = tk.Button(pencere, text="Save & Encrypt", command=save_encrypt)
button.pack(pady=5)

button1 = tk.Button(pencere, text="Decrypt", command=decrypt_file)
button1.pack(pady=5)


pencere.mainloop()
