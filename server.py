import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

clients = {}
lock = threading.Lock()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()


def timestamp():
    return datetime.now().strftime("%H:%M:%S")


def send(client, message):
    try:
        client.sendall((message + "\n").encode("utf-8"))
    except OSError:
        pass


def broadcast(message, team=None):
    with lock:
        for client, player in clients.items():
            if team is None or player["team"] == team:
                send(client, message)


def handle_client(client, address):
    username = None

    try:
        with client.makefile("r", encoding="utf-8") as reader:
            username = reader.readline().strip()
            team = reader.readline().strip().upper()

            if not username or team not in ("RED", "BLUE"):
                send(client, "[ERROR] Invalid username or team.")
                return

            with lock:
                clients[client] = {
                    "username": username,
                    "team": team
                }

            print(f"[CONNECTED] {username} | {team} | {address}")

            send(client, f"[SYSTEM] Welcome, {username}!")
            send(client, f"[SYSTEM] You joined {team} TEAM.")
            send(client, "[SYSTEM] Type /help for commands.")

            broadcast(
                f"[{timestamp()}] [SYSTEM] "
                f"{username} joined {team} TEAM."
            )

            channel = "GLOBAL"

            for message in reader:
                message = message.strip()

                if not message:
                    continue

                if message == "/quit":
                    break

                elif message == "/help":
                    send(client, "--- CANYON COMMS COMMANDS ---")
                    send(client, "/global - Global chat")
                    send(client, "/team - Team-only chat")
                    send(client, "/players - Online players")
                    send(client, "/quit - Disconnect")
                    send(client, "/help - Show commands")

                elif message == "/global":
                    channel = "GLOBAL"
                    send(client, "[SYSTEM] Global channel selected.")

                elif message == "/team":
                    channel = "TEAM"
                    send(client, f"[SYSTEM] {team} channel selected.")

                elif message == "/players":
                    with lock:
                        players = [
                            f"{p['username']} ({p['team']})"
                            for p in clients.values()
                        ]

                    send(client, "[ONLINE] " + ", ".join(players))

                else:
                    formatted = (
                        f"[{timestamp()}] [{channel}] "
                        f"[{team}] {username}: {message}"
                    )

                    print(formatted)

                    if channel == "TEAM":
                        broadcast(formatted, team)
                    else:
                        broadcast(formatted)

    except (OSError, UnicodeError):
        pass

    finally:
        with lock:
            player = clients.pop(client, None)

        client.close()

        if player:
            print(f"[DISCONNECTED] {username}")
            broadcast(f"[SYSTEM] {username} disconnected.")


print("=" * 50)
print("           CANYON COMMS NETWORK SERVER")
print("=" * 50)
print(f"[SERVER] Listening on {HOST}:{PORT}")
print("[SERVER] Waiting for players...")

while True:
    client, address = server.accept()

    threading.Thread(
        target=handle_client,
        args=(client, address),
        daemon=True
    ).start()