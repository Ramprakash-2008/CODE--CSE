import socket
import threading
import tkinter as tk
from tkinter import scrolledtext
import datetime

HOST = '192.168.137.1'
PORT = 55555

clients = []
names = []
clients_lock = threading.Lock()

class ServerGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("WhatsApp Server")

        self.chat_area = scrolledtext.ScrolledText(self.window)
        self.chat_area.pack(padx=10, pady=10)
        self.chat_area.config(state='disabled')

        self.entry = tk.Text(self.window, height=3)
        self.entry.pack(padx=10, pady=5)

        self.send_button = tk.Button(self.window, text="Send", command=self.send_message)
        self.send_button.pack(pady=(0, 10))

        self.window.protocol("WM_DELETE_WINDOW", self.stop)

        self.running = True

        threading.Thread(target=self.start_server, daemon=True).start()
        self.window.mainloop()

    def log(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert('end', message + '\n')
        self.chat_area.yview('end')
        self.chat_area.config(state='disabled')

    def send_message(self):
        text = self.entry.get("1.0", 'end').strip()
        if text:
            msg = f"[{datetime.datetime.now().strftime('%H:%M')}] SERVER: {text}"
            self.broadcast(msg)
            self.log(msg)
            self.entry.delete('1.0', 'end')

    def broadcast(self, message, _client=None):
        if isinstance(message, str):
            message = message.encode('utf-8')
        with clients_lock:
            for client in clients[:]:
                try:
                    client.send(message)
                except:
                    client.close()
                    if client in clients:
                        idx = clients.index(client)
                        clients.remove(client)
                        names.pop(idx)

    def handle_client(self, client):
        while self.running:
            try:
                message = client.recv(1024)
                if message:
                    decoded = message.decode('utf-8')
                    timestamped = f"[{datetime.datetime.now().strftime('%H:%M')}] {decoded}"
                    self.log(timestamped)
                    self.broadcast(timestamped)
                else:
                    break
            except:
                break

        with clients_lock:
            if client in clients:
                idx = clients.index(client)
                name = names[idx]
                leave_msg = f"[{datetime.datetime.now().strftime('%H:%M')}] {name} left the chat!"
                self.log(leave_msg)
                self.broadcast(leave_msg)
                clients.remove(client)
                names.remove(name)
        client.close()

    def start_server(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((HOST, PORT))
        server.listen()
        self.log(f"Server started on {HOST}:{PORT}")

        while self.running:
            try:
                client, addr = server.accept()
                client.send("NAME".encode('utf-8'))
                name = client.recv(1024).decode('utf-8')

                with clients_lock:
                    names.append(name)
                    clients.append(client)

                join_msg = f"[{datetime.datetime.now().strftime('%H:%M')}] {name} joined the chat!"
                self.log(join_msg)
                self.broadcast(join_msg)

                thread = threading.Thread(target=self.handle_client, args=(client,))
                thread.start()
            except:
                break

    def stop(self):
        self.running = False
        self.window.destroy()

if __name__ == "__main__":
    ServerGUI()
