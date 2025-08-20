from tkinter import messagebox
from tkinter import *
from tkinter import PhotoImage
from cryptography.fernet import Fernet
import os

def save_button():
    title = title_entry.get()
    message = secret_text.get("1.0",END)
    master = master_entry.get()

    if len(title) == 0 or len(message) == 0 or len(master) == 0:
        messagebox.showwarning("ERROR","You entered incomplete information. Please try again!!!")

window = Tk()
window.config(padx=70,pady=40)
#window.minsize(width=200,height=650)
window.title("Secret Notes")

img = PhotoImage(file="output.png")
img_label = Label(image=img)
img_label.pack()

title_label = Label(text="Enter Your Title")
title_label.pack()

title_entry = Entry()
title_entry.pack()

secret_label =Label(text="Enter Your Secret")
secret_label.pack()

secret_text = Text(width=30,height=15)
secret_text.pack()

master_label = Label(text="Enter Master Key")
master_label.pack()

master_entry = Entry()
master_entry.pack()

save_button =Button(text="save & Encrypt",command=save_button)
save_button.pack()

decrypt_button = Button(text="Decrypt")
decrypt_button.pack()

window.mainloop()