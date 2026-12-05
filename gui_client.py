import socket
import threading
import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import queue

HOST = "127.0.0.1"
PORT = 5000

BG = "#101820"
PANEL = "#1a2633"
TEXT = "#e2e8f0"
RED = "#ef4444"
BLUE = "#3b82f6"
GREEN = "#22c55e"


class CanyonComms:
    def __init__(self, root):
        self.root = root
        self.root.title("Canyon Comms | Red vs Blue")
        self.root.geometry("1000x650")
        self.root.minsize(800, 500)
        self.root.configure(bg=BG)

        self.client = None
        self.connected = False
        self.messages = queue.Queue()
        self.team = tk.StringVar(value="RED")
        self.channel = "GLOBAL"

        self.root.protocol("WM_DELETE_WINDOW", self.disconnect)

        self.show_login()
        self.root.after(100, self.process_messages)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_button(self, parent, text, command, color=PANEL):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=10
        )

    def show_login(self):
        self.clear_window()

        frame = tk.Frame(self.root, bg=PANEL, padx=50, pady=40)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame,
            text="CANYON COMMS",
            font=("Segoe UI", 32, "bold"),
            bg=PANEL,
            fg=TEXT
        ).pack(pady=(0, 5))

        tk.Label(
            frame,
            text="RED VS BLUE EDITION",
            font=("Segoe UI", 14, "bold"),
            bg=PANEL,
            fg="#94a3b8"
        ).pack(pady=(0, 30))

        tk.Label(
            frame,
            text="ENTER USERNAME",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 11, "bold")
        ).pack()

        self.username_entry = tk.Entry(
            frame,
            font=("Segoe UI", 14),
            bg=BG,
            fg=TEXT,
            insertbackground="white",
            relief="flat",
            justify="center"
        )
        self.username_entry.pack(ipady=10, pady=12, fill="x")
        self.username_entry.focus()

        tk.Label(
            frame,
            text="SELECT YOUR TEAM",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 11, "bold")
        ).pack(pady=10)

        team_frame = tk.Frame(frame, bg=PANEL)
        team_frame.pack(fill="x")

        for name, color in [("RED", RED), ("BLUE", BLUE)]:
            tk.Radiobutton(
                team_frame,
                text=name + " TEAM",
                variable=self.team,
                value=name,
                indicatoron=False,
                bg=color,
                fg="white",
                selectcolor=color,
                activebackground=color,
                activeforeground="white",
                font=("Segoe UI", 12, "bold"),
                relief="groove",
                padx=20,
                pady=12
            ).pack(side="left", expand=True, fill="x", padx=5)

        self.make_button(
            frame,
            "CONNECT TO SERVER",
            self.connect,
            "#15803d"
        ).pack(fill="x", pady=(25, 0))

        tk.Label(
            frame,
            text=f"TCP NETWORK | {HOST}:{PORT}",
            bg=PANEL,
            fg="#94a3b8",
            font=("Consolas", 10)
        ).pack(pady=(20, 0))

    def connect(self):
        self.username = self.username_entry.get().strip()

        if not self.username:
            messagebox.showwarning(
                "Username Required",
                "Please enter your username."
            )
            return

        try:
            self.client = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.client.settimeout(3)
            self.client.connect((HOST, PORT))
            self.client.settimeout(None)

            self.client.sendall(
                f"{self.username}\n{self.team.get()}\n".encode("utf-8")
            )

            self.connected = True
            self.show_chat()

            threading.Thread(
                target=self.receive_messages,
                daemon=True
            ).start()

            self.send_command("/players")

        except OSError:
            if self.client:
                self.client.close()

            self.client = None
            self.connected = False

            messagebox.showerror(
                "Connection Failed",
                "Unable to connect. Make sure server.py is running."
            )

    def show_chat(self):
        self.clear_window()

        team_color = RED if self.team.get() == "RED" else BLUE

        header = tk.Frame(self.root, bg=PANEL, padx=20, pady=15)
        header.pack(fill="x")

        tk.Label(
            header,
            text="CANYON COMMS",
            font=("Segoe UI", 23, "bold"),
            bg=PANEL,
            fg=TEXT
        ).pack(side="left")

        self.status = tk.Label(
            header,
            text="● CONNECTED",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 11, "bold")
        )
        self.status.pack(side="right")

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=10)

        sidebar = tk.Frame(body, bg=PANEL, width=230)
        sidebar.pack(side="left", fill="y", padx=(0, 10))
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text=self.username,
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(20, 5))

        tk.Label(
            sidebar,
            text=self.team.get() + " TEAM",
            bg=PANEL,
            fg=team_color,
            font=("Segoe UI", 12, "bold")
        ).pack(pady=(0, 25))

        tk.Label(
            sidebar,
            text="CHANNELS",
            bg=PANEL,
            fg="#94a3b8"
        ).pack(pady=5)

        self.make_button(
            sidebar,
            "# GLOBAL",
            lambda: self.switch_channel("GLOBAL")
        ).pack(fill="x", padx=10, pady=5)

        self.make_button(
            sidebar,
            "# TEAM CHAT",
            lambda: self.switch_channel("TEAM"),
            team_color
        ).pack(fill="x", padx=10, pady=5)

        tk.Label(
            sidebar,
            text="ONLINE PLAYERS",
            bg=PANEL,
            fg="#94a3b8"
        ).pack(pady=(25, 10))

        self.players = tk.Listbox(
            sidebar,
            bg=BG,
            fg=TEXT,
            relief="flat",
            font=("Segoe UI", 11),
            height=8
        )
        self.players.pack(fill="both", expand=True, padx=10)

        self.make_button(
            sidebar,
            "Refresh Players",
            lambda: self.send_command("/players")
        ).pack(fill="x", padx=10, pady=5)

        self.make_button(
            sidebar,
            "Disconnect",
            self.disconnect,
            "#991b1b"
        ).pack(fill="x", padx=10, pady=10)

        chat_panel = tk.Frame(body, bg=PANEL)
        chat_panel.pack(side="right", fill="both", expand=True)

        self.channel_label = tk.Label(
            chat_panel,
            text="# GLOBAL COMMS",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 15, "bold")
        )
        self.channel_label.pack(anchor="w", padx=15, pady=12)

        self.chat = ScrolledText(
            chat_panel,
            bg=BG,
            fg=TEXT,
            font=("Consolas", 11),
            relief="flat",
            wrap="word",
            state="disabled"
        )
        self.chat.pack(fill="both", expand=True, padx=10, pady=5)

        self.chat.tag_config("red", foreground=RED)
        self.chat.tag_config("blue", foreground=BLUE)
        self.chat.tag_config("system", foreground=GREEN)
        self.chat.tag_config("normal", foreground=TEXT)

        message_frame = tk.Frame(chat_panel, bg=PANEL)
        message_frame.pack(fill="x", padx=10, pady=10)

        self.message_entry = tk.Entry(
            message_frame,
            bg=BG,
            fg=TEXT,
            insertbackground="white",
            font=("Segoe UI", 12),
            relief="flat"
        )
        self.message_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=12,
            padx=(0, 10)
        )

        self.message_entry.bind("<Return>", self.send_message)

        self.make_button(
            message_frame,
            "SEND",
            self.send_message,
            "#2563eb"
        ).pack(side="right")

        self.message_entry.focus()

        tk.Label(
            self.root,
            text=f"TCP | {HOST}:{PORT} | Canyon Comms v1.0",
            bg=BG,
            fg="#94a3b8",
            font=("Consolas", 10)
        ).pack(pady=5)

    def receive_messages(self):
        try:
            with self.client.makefile("r", encoding="utf-8") as reader:
                for message in reader:
                    self.messages.put(("message", message.rstrip()))

        except (OSError, UnicodeError):
            pass

        finally:
            self.messages.put(("disconnect", ""))

    def process_messages(self):
        while not self.messages.empty():
            kind, message = self.messages.get()

            if kind == "disconnect":
                self.connected = False

                if self.client:
                    self.client.close()
                    self.client = None

                if hasattr(self, "status"):
                    self.status.config(
                        text="● DISCONNECTED",
                        fg=RED
                    )
                    self.display_message("[SYSTEM] Connection closed.")

            elif message.startswith("[ONLINE]"):
                self.players.delete(0, tk.END)

                players = message.replace("[ONLINE]", "", 1).strip()

                for player in players.split(", "):
                    if player:
                        self.players.insert(tk.END, player)

                        color = RED if player.endswith("(RED)") else BLUE
                        self.players.itemconfig(tk.END, fg=color)

            else:
                self.display_message(message)

                if "[SYSTEM]" in message and (
                    " joined " in message or
                    " disconnected." in message
                ):
                    self.send_command("/players")

        self.root.after(100, self.process_messages)

    def display_message(self, message):
        if "[SYSTEM]" in message:
            tag = "system"
        elif "[RED]" in message:
            tag = "red"
        elif "[BLUE]" in message:
            tag = "blue"
        else:
            tag = "normal"

        self.chat.config(state="normal")
        self.chat.insert(tk.END, message + "\n", tag)
        self.chat.config(state="disabled")
        self.chat.see(tk.END)

    def send_command(self, command):
        if not self.connected:
            return False

        try:
            self.client.sendall(
                (command + "\n").encode("utf-8")
            )
            return True

        except OSError:
            self.messages.put(("disconnect", ""))
            return False

    def switch_channel(self, channel):
        command = "/global" if channel == "GLOBAL" else "/team"

        if self.send_command(command):
            self.channel = channel

            label = (
                "# GLOBAL COMMS"
                if channel == "GLOBAL"
                else "# " + self.team.get() + " TEAM COMMS"
            )

            self.channel_label.config(text=label)

    def send_message(self, event=None):
        message = self.message_entry.get().strip()

        if message == "/quit":
            self.disconnect()
        elif message == "/global":
            self.switch_channel("GLOBAL")
            self.message_entry.delete(0, tk.END)
        elif message == "/team":
            self.switch_channel("TEAM")
            self.message_entry.delete(0, tk.END)
        elif message and self.send_command(message):
            self.message_entry.delete(0, tk.END)

    def disconnect(self):
        if self.connected:
            self.send_command("/quit")

        self.connected = False

        if self.client:
            try:
                self.client.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

            self.client.close()

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = CanyonComms(root)
    root.mainloop()