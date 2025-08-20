from tkinter import messagebox
from tkinter import *
from tkinter import PhotoImage
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_button():
    title = title_entry.get()
    message = secret_text.get("1.0",END)
    master = master_entry.get()

    if len(title) == 0 or len(message) == 0 or len(master) == 0:
        messagebox.showwarning("ERROR","You entered incomplete information. Please try again!!!")
    else:
        encrypted = encode(master,message)
        with open("MyNotes.txt","a") as MyNotes:
            MyNotes.write(f"\n{title}\n{encrypted}")

            title_entry.delete(0,END)
            secret_text.delete("1.0",END)
            master_entry.delete(0,END)

def decrypt_but():
    message_encrypted = secret_text.get("1.0",END)
    master = master_entry.get()

    if len(message_encrypted) == 0 or len(master) == 0:
        messagebox.showwarning("Error","You entered incomplete information. Please try again!!!")
    else:
        try:
            deccrypted = decode(master,message_encrypted)
            secret_text.delete("1.0",END)
            secret_text.insert("1.0",deccrypted)
        except:
            messagebox.showwarning("Error","This message is currently unencrypted.")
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

decrypt_button = Button(text="Decrypt",command=decrypt_but)
decrypt_button.pack()

window.mainloop()