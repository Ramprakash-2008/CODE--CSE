import os
import shutil
import time
from datetime import datetime

SOURCE_DIR = os.path.expanduser("C:/Users/ADMIN/Documents/pyfile")
DEST_DIR = os.path.expanduser("C:/Users/ADMIN/Documents/pyfile/new")
LOG_FILE = os.path.expanduser("C:/Users/ADMIN/Documents/pyfile/copy_log.txt")

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

def copy_py_files():
    for root, _, files in os.walk(SOURCE_DIR):
        for file in files:
            if file.endswith(".py"):
                src = os.path.join(root, file)
                dst = os.path.join(DEST_DIR, file)
                try:
                    os.makedirs(DEST_DIR, exist_ok=True)
                    shutil.copy2(src, dst)
                    log(f"Copied from: {src} → to: {dst}")
                except Exception as e:
                    log(f"Failed to copy {src}: {e}")

while True:
    copy_py_files()
    time.sleep(30)  # check every 30 seconds
