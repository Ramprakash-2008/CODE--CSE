import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext

HOST = '127.0.0.1'
PORT = 55555

class Client:
    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((HOST, PORT))

        msg = self.sock.recv(1024).decode('utf-8')
        if msg == 'NAME':
            self.name = simpledialog.askstring("Name", "Enter your name")
            self.sock.send(self.name.encode('utf-8'))

        self.gui_done = False
        self.running = True

        threading.Thread(target=self.gui_loop).start()
        threading.Thread(target=self.receive).start()

    def gui_loop(self):
        self.win = tk.Tk()
        self.win.title(f"Chat - {self.name}")

        self.chat_label = tk.Label(self.win, text="Chat:")
        self.chat_label.pack()

        self.text_area = scrolledtext.ScrolledText(self.win)
        self.text_area.pack()
        self.text_area.config(state='disabled')

        self.text_area.tag_config('self_msg', foreground='green', font=('Arial', 10, 'bold'))
        self.text_area.tag_config('other_msg', foreground='blue', font=('Arial', 10))
        self.text_area.tag_config('server_msg', foreground='red', font=('Arial', 10, 'italic'))

        self.msg_label = tk.Label(self.win, text="Message:")
        self.msg_label.pack()

        self.input_area = tk.Text(self.win, height=3)
        self.input_area.pack()

        self.send_button = tk.Button(self.win, text="Send", command=self.write)
        self.send_button.pack()

        self.win.protocol("WM_DELETE_WINDOW", self.stop)
        self.gui_done = True
        self.win.mainloop()

    def write(self):
        text = self.input_area.get('1.0', 'end').strip()
        if text:
            message = f"{self.name}: {text}"
            try:
                self.sock.send(message.encode('utf-8'))
            except:
                print("Send failed")
            self.input_area.delete('1.0', 'end')

    def receive(self):
        while self.running:
            try:
                message = self.sock.recv(1024).decode('utf-8')
                if self.gui_done:
                    self.text_area.config(state='normal')

                    # SERVER message
                    if message.startswith("[") and "SERVER:" in message:
                        self.text_area.insert('end', message + "\n", 'server_msg')

                    # USER message
                    elif message.startswith("[") and ":" in message:
                        try:
                            content = message.split("] ", 1)[1]
                            sender = content.split(":", 1)[0].strip()
                            if sender == self.name:
                                # Replace name with 🟢 You
                                display_msg = message.replace(sender, "🟢 You", 1)
                                self.text_area.insert('end', display_msg + "\n", 'self_msg')
                            else:
                                self.text_area.insert('end', message + "\n", 'other_msg')
                        except:
                            self.text_area.insert('end', message + "\n", 'server_msg')
                    else:
                        # join/leave or unknown
                        self.text_area.insert('end', message + "\n", 'server_msg')

                    self.text_area.yview('end')
                    self.text_area.config(state='disabled')
            except Exception as e:
                print("Error receiving:", e)
                break

    def stop(self):
        self.running = False
        self.win.destroy()
        self.sock.close()

if __name__ == "__main__":
    Client()
