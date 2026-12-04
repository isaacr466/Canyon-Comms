import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

print("=" * 50)
print("              CANYON COMMS")
print("           RED VS BLUE EDITION")
print("=" * 50)

username = input("Enter your username: ").strip()

while not username:
    username = input("Enter a valid username: ").strip()

print("\nChoose your team:")
print("1. RED TEAM")
print("2. BLUE TEAM")

while True:
    choice = input("Select team (1 or 2): ")

    if choice == "1":
        team = "RED"
        break
    elif choice == "2":
        team = "BLUE"
        break
    else:
        print("Invalid selection.")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))
    client.sendall(f"{username}\n{team}\n".encode("utf-8"))
except OSError:
    print("[ERROR] Unable to connect to server.")
    client.close()
    raise SystemExit


def receive_messages():
    try:
        with client.makefile("r", encoding="utf-8") as reader:
            for message in reader:
                print(message.rstrip())
    except OSError:
        pass


threading.Thread(
    target=receive_messages,
    daemon=True
).start()

print("\n[SYSTEM] Connected to Canyon Comms!")
print("[SYSTEM] Type /help for available commands.")

try:
    while True:
        message = input()

        if message.strip():
            client.sendall((message + "\n").encode("utf-8"))

        if message == "/quit":
            break

except (OSError, KeyboardInterrupt, EOFError):
    pass

finally:
    client.close()
    print("[SYSTEM] Connection closed.")