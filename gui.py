import customtkinter as ctk
import subprocess

ctk.set_appearance_mode("dark")

root = ctk.CTk()
root.title("Face Attendance System")
root.geometry("400x300")


def register():
    subprocess.Popen(["python3", "register.py"])


def login():
    subprocess.Popen(["python3", "recognize.py"])


title = ctk.CTkLabel(root, text="AI Face Attendance",
                     font=("Arial", 24))
title.pack(pady=30)

btn1 = ctk.CTkButton(root,
                     text="Register New User",
                     command=register)
btn1.pack(pady=20)

btn2 = ctk.CTkButton(root,
                     text="Mark Attendance",
                     command=login)
btn2.pack(pady=20)

root.mainloop()