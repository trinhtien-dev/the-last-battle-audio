import socket, threading

HOST = "127.0.0.1"
PORT = 20000

def handle_client(sock, addr):
    print(f"[SERVER]: Server connected with {addr[0]}:{addr[1]}")
    with sock:
        while True:
            data = sock.recv(1024)
            if not data: break

            content = data.decode("utf-8")
            respone = "[SERVER] Answer: " + content.upper()
            sock.sendall(respone.encode("utf-8"))

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server.bind((HOST, PORT))
        server.listen()
        print(f"[SERVER]: Server {HOST}:{PORT} is listenning...")

        while True:
            conn, addr = server.accept()

            thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            thread.start()
            print(f"[SERVER]: The number of clients are connecting: {threading.active_count() - 1}")
if __name__ == "__main__":
    main()