import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

clients = []
clients_lock = threading.Lock()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()


def broadcast(message):
    with clients_lock:
        for client in clients:
            try:
                client.sendall(message.encode("utf-8"))
            except OSError:
                pass


def handle_client(client, address):
    print(f"[CONNECTED] {address}")

    try:
        client.sendall(
            "[SYSTEM] Welcome to Canyon Comms!\n".encode("utf-8")
        )

        with clients_lock:
            clients.append(client)

        broadcast("[SYSTEM] A new player has joined.\n")

        with client.makefile("r", encoding="utf-8") as reader:
            for message in reader:
                message = message.strip()

                if not message:
                    continue

                print(f"[MESSAGE] {address}: {message}")
                broadcast(f"Player {address[1]}: {message}\n")

    except (OSError, UnicodeError):
        pass

    finally:
        with clients_lock:
            if client in clients:
                clients.remove(client)

        client.close()

        print(f"[DISCONNECTED] {address}")
        broadcast("[SYSTEM] A player has disconnected.\n")


print("=" * 45)
print("       CANYON COMMS NETWORK SERVER")
print("=" * 45)
print(f"[SERVER] Listening on {HOST}:{PORT}")
print("[SERVER] Waiting for players...")

while True:
    client, address = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(client, address),
        daemon=True
    )

    thread.start()