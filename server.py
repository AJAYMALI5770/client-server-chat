"""
server.py - Simple TCP chat server using Python sockets.

Listens on a port, accepts one client, receives messages, replies to each,
and closes the connection after MAX_EXCHANGES message exchanges.
"""
import socket

HOST = "127.0.0.1"   # localhost (use "0.0.0.0" to accept connections from other machines)
PORT = 5000          # port the server listens on
MAX_EXCHANGES = 3    # minimum 3 message exchanges before closing


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Allow quick restart of the server on the same port
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"[SERVER] Listening on {HOST}:{PORT}")
    print("[SERVER] Status: Waiting for a client connection...")

    conn, addr = server_socket.accept()
    client_ip, client_port = addr
    print("[SERVER] Status: CONNECTED")
    print(f"[SERVER] Client IP Address : {client_ip}")
    print(f"[SERVER] Client Port Number: {client_port}")

    with conn:
        for i in range(1, MAX_EXCHANGES + 1):
            data = conn.recv(1024)
            if not data:
                print("[SERVER] Client closed the connection early.")
                break
            message = data.decode("utf-8")
            print(f"[SERVER] Received ({i}/{MAX_EXCHANGES}) from client: {message}")

            reply = f"Server received your message #{i}: '{message}'"
            conn.sendall(reply.encode("utf-8"))
            print(f"[SERVER] Sent reply ({i}/{MAX_EXCHANGES}): {reply}")

    print("[SERVER] Status: DISCONNECTED (chat session ended)")
    server_socket.close()


if __name__ == "__main__":
    main()
