import socket
import threading
import tkinter as tk
from tkinter import simpledialog
from tkinter.scrolledtext import ScrolledText
from datetime import datetime

HOST = "localhost"
PORT = 9999

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# GUI
root = tk.Tk()
root.title("Network Chat Application")

chat_area = ScrolledText(root)
chat_area.pack(padx=10, pady=10)
chat_area.config(state='disabled')

msg_entry = tk.Entry(root)
msg_entry.pack(fill='x', padx=10, pady=5)

name = simpledialog.askstring("Login", "Enter your username")

def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            chat_area.config(state='normal')
            chat_area.insert(tk.END, message + "\n")
            chat_area.config(state='disabled')

        except:
            break

def send(event=None):
    msg = msg_entry.get()

    timestamp = datetime.now().strftime("%H:%M:%S")

    message = f"[{timestamp}] {name}: {msg}"

    client.send(message.encode())

    msg_entry.delete(0, tk.END)

msg_entry.bind("<Return>", send)

receive_thread = threading.Thread(target=receive)
receive_thread.start()

root.mainloop()