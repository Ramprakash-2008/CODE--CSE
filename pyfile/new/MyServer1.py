import socket

def main():
    host = 'localhost'
    port = 6666

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((host, port))
        server_socket.listen(1)
        print("Server is waiting for a client...")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Client connected from {addr}")
            message = conn.recv(1024).decode('utf-8')
            print("Message from client:", message)

if __name__ == "__main__":
    main()
