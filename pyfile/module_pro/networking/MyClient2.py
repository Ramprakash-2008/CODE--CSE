# client.py
import socket

def start_client():
    host = 'localhost'
    port = 6666

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    try:
        while True:
            message = input("Client: ")
            client_socket.send(message.encode())

            if message.lower() == 'exit':
                break

            server_message = client_socket.recv(1024).decode()
            print(f"Server: {server_message}")
    except Exception as e:
        print("Error:", e)
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
