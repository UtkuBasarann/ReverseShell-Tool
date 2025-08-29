import socket

HOST = ""          # Tüm arayüzlerde dinler
PORT = 15555       # client.py ile aynı olmalı

def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"Listening on port {PORT} ...")
    except Exception as e:
        print(f"Error binding socket: {e}")
        return

    while True:
        print("Waiting for connection...")
        conn, addr = s.accept()
        print(f"Connection established: {addr[0]}:{addr[1]}")
        handle_client(conn)
        conn.close()

def handle_client(conn):
    while True:
        cmd = input("Enter command: ")

        if cmd.strip() == "":
            continue

        if cmd == "quit":
            conn.send("quit".encode("utf-8"))
            break

        try:
            conn.send(cmd.encode("utf-8"))
            response = conn.recv(8192).decode("utf-8", errors="replace")
            print(response)
        except Exception as e:
            print(f"Connection lost: {e}")
            break

if __name__ == "__main__":
    start_server()
