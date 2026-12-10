"""
client.py - Simple TCP chat client using Python sockets.

Connects to the server, sends user-entered messages, and displays the
server's responses for MAX_EXCHANGES exchanges, then disconnects.
"""
import socket

SERVER_HOST = "127.0.0.1"   # IP address of the server
SERVER_PORT = 5000          # must match the server's port
MAX_EXCHANGES = 3           # minimum 3 message exchanges


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
    except ConnectionRefusedError:
        print("[CLIENT] Status: CONNECTION FAILED - is the server running?")
        return

    local_ip, local_port = client_socket.getsockname()
    print("[CLIENT] Status: CONNECTED")
    print(f"[CLIENT] Client IP Address : {local_ip}")
    print(f"[CLIENT] Client Port Number: {local_port}")
    print(f"[CLIENT] Server            : {SERVER_HOST}:{SERVER_PORT}")

    for i in range(1, MAX_EXCHANGES + 1):
        message = input(f"[CLIENT] Enter message {i}/{MAX_EXCHANGES}: ")
        client_socket.sendall(message.encode("utf-8"))

        response = client_socket.recv(1024).decode("utf-8")
        print(f"[CLIENT] Server response: {response}")

    client_socket.close()
    print("[CLIENT] Status: DISCONNECTED (chat session ended)")


if __name__ == "__main__":
    main()
