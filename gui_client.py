import socket
import threading
import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import queue
import re

HOST = "127.0.0.1"
PORT = 5000

BG = "#101820"
PANEL = "#1a2633"
TEXT = "#e2e8f0"
RED = "#f87171"
BLUE = "#60a5fa"
GREEN = "#4ade80"
MUTED = "#94a3b8"


class CanyonComms:
    def __init__(self, root):
        self.root = root
        self.root.title("Canyon Comms | Red vs Blue")
        self.root.geometry("1100x720")
        self.root.minsize(850, 550)
        self.root.configure(bg=BG)

        self.client = None
        self.connected = False
        self.messages = queue.Queue()

        self.team = tk.StringVar(value="RED")
        self.channel = "GLOBAL"
        self.sound_enabled = True

        self.history = {
            "GLOBAL": [],
            "TEAM": []
        }

        self.unread = {
            "GLOBAL": 0,
            "TEAM": 0
        }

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
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=8
        )

    def label(self, parent, text, size=11, color=TEXT, bg=PANEL):
        return tk.Label(
            parent,
            text=text,
            font=("Segoe UI", size, "bold"),
            bg=bg,
            fg=color
        )

    def show_login(self):
        self.clear_window()

        frame = tk.Frame(
            self.root,
            bg=PANEL,
            padx=45,
            pady=30
        )
        frame.place(relx=0.5, rely=0.5, anchor="center")

        self.label(
            frame, "CANYON COMMS", 32
        ).pack(pady=5)

        self.label(
            frame, "RED VS BLUE EDITION", 14, MUTED
        ).pack(pady=(0, 20))

        self.label(
            frame, "ENTER USERNAME"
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

        self.username_entry.pack(
            fill="x", ipady=10, pady=10
        )
        self.username_entry.focus()

        self.label(
            frame, "SELECT YOUR TEAM"
        ).pack(pady=10)

        team_frame = tk.Frame(frame, bg=PANEL)
        team_frame.pack(fill="x")

        self.team_buttons = {}

        for name in ("RED", "BLUE"):
            button = self.make_button(
                team_frame,
                name + " TEAM",
                lambda n=name: self.select_team(n)
            )

            button.pack(
                side="left",
                expand=True,
                fill="x",
                padx=5
            )

            self.team_buttons[name] = button

        self.selection_label = self.label(
            frame, "", 11
        )
        self.selection_label.pack(pady=12)

        self.select_team("RED")

        self.make_button(
            frame,
            "CONNECT TO SERVER",
            self.connect,
            "#15803d"
        ).pack(fill="x", pady=10)

        self.label(
            frame,
            f"TCP NETWORK | {HOST}:{PORT}",
            10,
            MUTED
        ).pack(pady=10)

        self.username_entry.bind(
            "<Return>", lambda event: self.connect()
        )

    def select_team(self, team):
        self.team.set(team)

        for name, button in self.team_buttons.items():
            selected = name == team

            color = (
                "#dc2626" if name == "RED"
                else "#2563eb"
            )

            button.config(
                text=("SELECTED: " if selected else "") + name,
                bg=color if selected else "#334155"
            )

        self.selection_label.config(
            text=team + " TEAM SELECTED",
            fg=RED if team == "RED" else BLUE
        )

    def connect(self):
        self.username = self.username_entry.get().strip()

        if not self.username:
            messagebox.showwarning(
                "Username Required",
                "Please enter a username."
            )
            return

        if len(self.username) > 24 or any(
            char in self.username for char in "\r\n,[]()"
        ):
            messagebox.showwarning(
                "Invalid Username",
                "Use up to 24 characters without commas or brackets."
            )
            return

        try:
            self.client = socket.create_connection(
                (HOST, PORT),
                timeout=3
            )

            self.client.settimeout(None)

            self.client.sendall(
                f"{self.username}\n{self.team.get()}\n".encode("utf-8")
            )

        except OSError:
            if self.client:
                self.client.close()

            self.client = None

            messagebox.showerror(
                "Connection Failed",
                "Make sure server.py is running."
            )
            return

        self.connected = True
        self.show_chat()

        threading.Thread(
            target=self.receive_messages,
            args=(self.client,),
            daemon=True
        ).start()

        self.send_command("/players")

    def show_chat(self):
        self.clear_window()

        team_color = RED if self.team.get() == "RED" else BLUE

        header = tk.Frame(
            self.root, bg=PANEL, padx=15, pady=10
        )
        header.pack(fill="x")

        self.label(
            header, "CANYON COMMS", 23
        ).pack(side="left")

        self.status = self.label(
            header, "CONNECTED", 11, GREEN
        )
        self.status.pack(side="right", padx=10)

        self.make_button(
            header,
            "DISCONNECT",
            self.disconnect,
            "#991b1b"
        ).pack(side="right", padx=5)

        self.make_button(
            header,
            "HELP",
            self.show_help
        ).pack(side="right", padx=5)

        self.sound_button = self.make_button(
            header,
            "SOUND: ON",
            self.toggle_sound
        )
        self.sound_button.pack(side="right", padx=5)

        footer = tk.Frame(self.root, bg=BG)
        footer.pack(side="bottom", fill="x")

        self.label(
            footer,
            f"TCP | {HOST}:{PORT} | Canyon Comms v2.0",
            10,
            MUTED,
            BG
        ).pack(pady=5)

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=10)

        sidebar = tk.Frame(body, bg=PANEL, width=230)
        sidebar.pack(side="left", fill="y", padx=(0, 10))
        sidebar.pack_propagate(False)

        self.label(
            sidebar, self.username, 16
        ).pack(pady=(15, 5))

        self.label(
            sidebar,
            self.team.get() + " TEAM",
            12,
            team_color
        ).pack(pady=(0, 15))

        self.label(
            sidebar, "CHANNELS", 10, MUTED
        ).pack(pady=5)

        self.channel_buttons = {}

        for channel in ("GLOBAL", "TEAM"):
            button = self.make_button(
                sidebar,
                channel,
                lambda c=channel: self.switch_channel(c)
            )

            button.pack(fill="x", padx=10, pady=4)
            self.channel_buttons[channel] = button

        self.make_button(
            sidebar,
            "REFRESH PLAYERS",
            lambda: self.send_command("/players")
        ).pack(side="bottom", fill="x", padx=10, pady=10)

        self.player_count = self.label(
            sidebar, "ONLINE PLAYERS (0)", 10, MUTED
        )
        self.player_count.pack(pady=(20, 10))

        self.players = tk.Listbox(
            sidebar,
            bg=BG,
            fg=TEXT,
            relief="flat",
            font=("Segoe UI", 11),
            height=4
        )

        self.players.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        chat_panel = tk.Frame(body, bg=PANEL)
        chat_panel.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.channel_label = self.label(
            chat_panel, "# GLOBAL COMMS", 15
        )
        self.channel_label.pack(
            anchor="w", padx=15, pady=10
        )

        message_frame = tk.Frame(chat_panel, bg=PANEL)
        message_frame.pack(
            side="bottom", fill="x", padx=10, pady=10
        )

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
            ipady=10,
            padx=(0, 10)
        )

        self.message_entry.bind(
            "<Return>", self.send_message
        )

        self.send_button = self.make_button(
            message_frame,
            "SEND",
            self.send_message,
            "#2563eb"
        )
        self.send_button.pack(side="right")

        self.chat = ScrolledText(
            chat_panel,
            bg=BG,
            fg=TEXT,
            font=("Consolas", 11),
            relief="flat",
            wrap="word",
            state="disabled"
        )

        self.chat.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        self.chat.tag_config("red", foreground=RED)
        self.chat.tag_config("blue", foreground=BLUE)
        self.chat.tag_config("system", foreground=GREEN)
        self.chat.tag_config("normal", foreground=TEXT)

        self.update_channel_buttons()
        self.message_entry.focus()

    def receive_messages(self, connection):
        try:
            with connection.makefile(
                "r", encoding="utf-8"
            ) as reader:
                for message in reader:
                    self.messages.put(
                        ("message", message.rstrip())
                    )

        except (OSError, UnicodeError):
            pass

        finally:
            self.messages.put(("disconnect", ""))

    def process_messages(self):
        for _ in range(200):
            try:
                kind, message = self.messages.get_nowait()
            except queue.Empty:
                break

            if kind == "disconnect":
                self.handle_connection_closed()

            elif message.startswith("[ONLINE]"):
                self.update_players(message)

            else:
                self.route_message(message)

        self.root.after(100, self.process_messages)

    def update_players(self, message):
        self.players.delete(0, tk.END)

        content = message.replace("[ONLINE]", "", 1).strip()

        players = [
            player for player in content.split(", ")
            if player
        ]

        for index, player in enumerate(players):
            self.players.insert(tk.END, player)

            color = (
                RED if player.endswith("(RED)")
                else BLUE
            )

            self.players.itemconfig(index, fg=color)

        self.player_count.config(
            text=f"ONLINE PLAYERS ({len(players)})"
        )

    def route_message(self, message):
        match = re.match(
            r"^\[\d{2}:\d{2}:\d{2}\] "
            r"\[(GLOBAL|TEAM)\] "
            r"\[(RED|BLUE)\] ([^:]+):",
            message
        )

        if match:
            channel, team, sender = match.groups()

            tag = "red" if team == "RED" else "blue"

            self.store_message(channel, message, tag)

            if channel != self.channel:
                self.unread[channel] += 1
                self.update_channel_buttons()

            if self.sound_enabled and sender != self.username:
                self.play_sound()

        else:
            tag = (
                "system"
                if "[SYSTEM]" in message
                else "normal"
            )

            for channel in ("GLOBAL", "TEAM"):
                self.store_message(channel, message, tag)

            if "[SYSTEM]" in message and (
                " joined " in message
                or " disconnected." in message
            ):
                self.send_command("/players")

    def store_message(self, channel, message, tag):
        self.history[channel].append((message, tag))

        if channel == self.channel:
            self.display_message(message, tag)

    def display_message(self, message, tag):
        self.chat.config(state="normal")

        self.chat.insert(
            tk.END, message + "\n", tag
        )

        self.chat.config(state="disabled")
        self.chat.see(tk.END)

    def render_history(self):
        self.chat.config(state="normal")
        self.chat.delete("1.0", tk.END)

        for message, tag in self.history[self.channel]:
            self.chat.insert(
                tk.END, message + "\n", tag
            )

        self.chat.config(state="disabled")
        self.chat.see(tk.END)

    def update_channel_buttons(self):
        for channel, button in self.channel_buttons.items():
            count = self.unread[channel]

            label = (
                "# GLOBAL"
                if channel == "GLOBAL"
                else "# TEAM CHAT"
            )

            if count:
                label += f" ({count})"

            if channel == self.channel:
                if channel == "GLOBAL":
                    color = "#475569"
                else:
                    color = (
                        "#b91c1c"
                        if self.team.get() == "RED"
                        else "#1d4ed8"
                    )
            else:
                color = "#253444"

            button.config(text=label, bg=color)

    def switch_channel(self, channel):
        command = (
            "/global"
            if channel == "GLOBAL"
            else "/team"
        )

        if not self.send_command(command):
            return

        self.channel = channel
        self.unread[channel] = 0

        label = (
            "# GLOBAL COMMS"
            if channel == "GLOBAL"
            else "# " + self.team.get() + " TEAM COMMS"
        )

        self.channel_label.config(text=label)

        self.render_history()
        self.update_channel_buttons()
        self.message_entry.focus()

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled

        self.sound_button.config(
            text="SOUND: ON" if self.sound_enabled else "SOUND: OFF"
        )

    def play_sound(self):
        self.root.bell()

    def show_help(self):
        messagebox.showinfo(
            "Canyon Comms | Help",
            "WELCOME TO CANYON COMMS\n\n"
            "GLOBAL: Chat with all connected players.\n"
            "TEAM CHAT: Chat only with your team.\n"
            "SOUND: Enable or mute notifications.\n"
            "REFRESH PLAYERS: Update the player list.\n\n"
            "AVAILABLE COMMANDS\n\n"
            "/global - Select global chat\n"
            "/team - Select team chat\n"
            "/players - Refresh online players\n"
            "/help - Display this guide\n"
            "/quit - Disconnect\n\n"
            "Press Enter to send a message."
        )

    def send_command(self, command):
        if not self.connected or not self.client:
            return False

        try:
            self.client.sendall(
                (command + "\n").encode("utf-8")
            )
            return True

        except OSError:
            self.handle_connection_closed()
            return False

    def send_message(self, event=None):
        message = self.message_entry.get().strip()

        if not message:
            return

        if message == "/quit":
            self.disconnect()
            return

        elif message == "/global":
            self.switch_channel("GLOBAL")

        elif message == "/team":
            self.switch_channel("TEAM")

        elif message == "/help":
            self.show_help()

        elif not self.send_command(message):
            return

        self.message_entry.delete(0, tk.END)

    def handle_connection_closed(self):
        if not self.connected:
            return

        self.connected = False

        if self.client:
            try:
                self.client.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

            self.client.close()
            self.client = None

        self.status.config(
            text="DISCONNECTED",
            fg=RED
        )

        self.players.delete(0, tk.END)
        self.player_count.config(text="ONLINE PLAYERS (0)")

        self.message_entry.config(state="disabled")
        self.send_button.config(state="disabled")

        for channel in ("GLOBAL", "TEAM"):
            self.store_message(
                channel,
                "[SYSTEM] Connection closed.",
                "system"
            )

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
            self.client = None

        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = CanyonComms(root)
    root.mainloop()