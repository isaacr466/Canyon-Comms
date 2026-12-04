import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))
except OSError:
    print("[ERROR] Unable to connect to Canyon Comms.")
    raise SystemExit


def receive_messages():
    try:
        with client.makefile("r", encoding="utf-8") as reader:
            for message in reader:
                print(message.rstrip())

    except OSError:
        pass

    print("[SYSTEM] Disconnected from server.")


print("=" * 45)
print("          WELCOME TO CANYON COMMS")
print("=" * 45)
print("[SYSTEM] Connected successfully!")
print("[SYSTEM] Type /quit to disconnect.")

receive_thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

receive_thread.start()

try:
    while True:
        message = input()

        if message.lower() == "/quit":
            break

        if message.strip():
            client.sendall((message + "\n").encode("utf-8"))

except (OSError, KeyboardInterrupt, EOFError):
    pass

finally:
    client.close()