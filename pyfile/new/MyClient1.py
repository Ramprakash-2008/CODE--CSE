import socket

def main():
    host = 'localhost'
    port = 6666

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))
        message = input("Enter a message to send to the server: ")
        client_socket.sendall(message.encode('utf-8'))

if __name__ == "__main__":
    main()
