import tkinter as tk
from tkinter import filedialog, Listbox, Scrollbar
import os
import pygame

# Initialize pygame mixer
pygame.init()
pygame.mixer.init()

def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        music_files = [f for f in os.listdir(folder_selected)
                       if f.endswith(('.mp3', '.wav'))]
        listbox.delete(0, tk.END)
        for music in music_files:
            listbox.insert(tk.END, os.path.join(folder_selected, music))
        status_label.config(text=f"Loaded {len(music_files)} file(s)")

def play_selected():
    try:
        selected = listbox.get(tk.ACTIVE)
        pygame.mixer.music.load(selected)
        pygame.mixer.music.play()
        status_label.config(text=f"Playing: {os.path.basename(selected)}")
    except Exception as e:
        status_label.config(text=f"Error: {e}")

def stop_music():
    pygame.mixer.music.stop()
    status_label.config(text="Stopped")

# GUI Setup
root = tk.Tk()
root.title("Folder Music Player")
root.geometry("500x400")

tk.Button(root, text="Browse Music Folder", command=browse_folder).pack(pady=10)

# Listbox with scrollbar
frame = tk.Frame(root)
frame.pack(pady=5)
scrollbar = Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = Listbox(frame, width=60, height=10, yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT)
scrollbar.config(command=listbox.yview)

tk.Button(root, text="Play Selected", command=play_selected).pack(pady=5)
tk.Button(root, text="Stop", command=stop_music).pack(pady=5)

status_label = tk.Label(root, text="", fg="blue")
status_label.pack(pady=10)

root.mainloop()
