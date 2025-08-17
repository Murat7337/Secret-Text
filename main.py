import os.path
import tkinter
import tkinter as tk
from os import mkdir
from tkinter import PhotoImage

import string
import secrets
alphabet = string.ascii_letters + string.digits
password = ''.join(secrets.choice(alphabet) for i in range(8))

import string
import secrets
alphabet = string.ascii_letters + string.digits
while True:
    password = ''.join(secrets.choice(alphabet) for i in range(10))
    if (any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and sum(c.isdigit() for c in password) >= 3):
        break


# Ana pencere
pencere = tk.Tk()
pencere.title("SECRET")
pencere.geometry("400x800")
pencere.config(padx=20, pady=20)

# Logo resmi (PNG ya da GIF olmalı)
logo = PhotoImage(file="logo.png")
logo = logo.subsample(3,3)

# 1. Pencere logosu (sol üstte gözüken simge)
pencere.iconphoto(False, logo)

# 2. Pencerenin içine logo yerleştirme
etiket = tk.Label(pencere, image=logo)
etiket.pack(pady=30)



my_label = tk.Label(text = "Enter your title", font=("Arial", 15,"italic"))
my_label.pack(pady=3, padx=3)

my_entry = tk.Entry(pencere, font=("Arial", 15,"italic"), bd=2,width=25)
my_entry.pack(pady=3 , padx=3)


def text_olusturma():

    with open(my_entry.get(), "w") as f:
        f.write(text.get("1.0", tk.END))


my_label1 = tk.Label(text = "Enter your Secret", font=("Arial", 15,"italic"))
my_label1.pack(pady=10, padx=10)

text = tkinter.Text(widt=30, height=15)
text.config(padx=20, pady=20)
text.pack()

my_label2 = tk.Label(text = "Enter master key", font=("Arial", 15,"italic"))
my_label2.pack(pady=3, padx=3)

my_entry1 = tk.Entry(pencere, font=("Arial", 15,"italic"), bd=2,width=25)
my_entry1.pack(pady=3 , padx=3)


button = tkinter.Button(pencere, text="Save & Encrypt",command=text_olusturma)
button.config(padx=3, pady=3)
button.pack()

button1 = tkinter.Button(pencere, text="Decrypt",command=text_olusturma)
button1.config(padx=3, pady=3)
button1.pack()


pencere.mainloop()
