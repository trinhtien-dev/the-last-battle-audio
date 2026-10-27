import socket

HOST = "127.0.0.1"
PORT = 20000

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print(f"[CLIENT]: Client connected with server {HOST}:{PORT}")
        print(f"Enter 'quit' to quit")
        while True:
            msg = input("[CLIENT]: Enter your message: ")
            if msg.lower() == "quit":
                break
            client.sendall(msg.encode("utf-8"))

            respone = client.recv(1024)
            if not respone: break
            print(f"[CLIENT]: Respone from server: {respone.decode("utf-8")}")

if __name__ == "__main__":
    main()