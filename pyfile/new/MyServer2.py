# server.py
import socket

def start_server():
    host = 'localhost'
    port = 6666

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)
    print("Server is waiting for a client...")

    conn, addr = server_socket.accept()
    print(f"Client connected from {addr}")

    try:
        while True:
            client_message = conn.recv(1024).decode()
            if client_message.lower() == 'exit':
                print("Client disconnected.")
                break
            print(f"Client: {client_message}")

            server_message = input("Server: ")
            conn.send(server_message.encode())
    except Exception as e:
        print("Error:", e)
    finally:
        conn.close()
        server_socket.close()

if __name__ == "__main__":
    start_server()
