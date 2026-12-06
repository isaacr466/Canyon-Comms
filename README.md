# 🔴 Canyon Comms 🔵

### Red vs. Blue Inspired Multiplayer Communication System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Protocol](https://img.shields.io/badge/Protocol-TCP-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## 📖 Project Overview

Canyon Comms is a multiplayer network communication application inspired by Red vs. Blue.

The application allows multiple users to connect to a centralized server, select a team, and communicate in real time through global and team-specific chat channels.

Developed as a final Network Application Project, Canyon Comms demonstrates practical computer networking concepts through a functional TCP client-server application with both terminal-based and graphical interfaces.

## 🎯 Project Objectives

- Implement a functional client-server architecture.
- Establish reliable communication using TCP sockets.
- Support multiple simultaneous client connections.
- Implement multithreading and message routing.
- Develop global and team-specific communication channels.
- Create an interactive Red vs. Blue inspired experience.
- Demonstrate real-world network communication concepts.

## 🎮 Features

### Completed Features

- [x] TCP client-server communication
- [x] Multithreaded server
- [x] Multiple simultaneous client connections
- [x] Custom usernames
- [x] Red and Blue team selection
- [x] Global chat
- [x] Team-only chat
- [x] Message timestamps
- [x] Online player list
- [x] Connection and disconnection notifications
- [x] Interactive chat commands
- [x] Graphical user interface
- [x] Red vs. Blue inspired visual design
- [x] Separate global and team chat histories
- [x] Unread message indicators
- [x] Sound notification controls
- [x] Help menu and connection controls

## 🌐 Network Architecture

Canyon Comms uses a centralized client-server architecture. Clients connect to a central TCP server, which manages connections and routes messages to the appropriate recipients.

```mermaid
flowchart TD
    S["Canyon Comms Server<br/>127.0.0.1:5000"]
    R1["Red Team Client 1"]
    R2["Red Team Client 2"]
    B1["Blue Team Client 1"]
    B2["Blue Team Client 2"]

    S <--> R1
    S <--> R2
    S <--> B1
    S <--> B2

    style S fill:#334155,color:#fff
    style R1 fill:#b91c1c,color:#fff
    style R2 fill:#b91c1c,color:#fff
    style B1 fill:#1d4ed8,color:#fff
    style B2 fill:#1d4ed8,color:#fff
```

### Network Configuration

| Configuration | Value |
|---|---|
| Protocol | TCP |
| IP Address | 127.0.0.1 |
| Port | 5000 |
| Architecture | Client-Server |
| Concurrency | Multithreading |
| Encoding | UTF-8 |

The current implementation uses localhost for development and testing. Multiple clients can connect from the same computer.

### Communication Flow

1. The server creates a TCP socket and listens for incoming connections.
2. A client establishes a TCP connection with the server.
3. The client submits a username and team selection.
4. The server creates a separate thread to handle the connected client.
5. The client sends messages through its TCP connection.
6. The server processes and routes messages according to the selected channel.
7. Connected clients receive the appropriate messages.
8. When a client disconnects, the server updates its connected-player information and notifies other clients.

## 🛠️ Technologies Used

- **Python 3:** Main programming language.
- **TCP/IP:** Reliable network communication.
- **Socket Library:** Establishes client-server connections.
- **Threading Library:** Supports multiple simultaneous clients.
- **Tkinter:** Provides the graphical user interface.
- **Git:** Version control.
- **GitHub:** Source code hosting and project documentation.
- **Visual Studio Code:** Development environment.

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/isaacr466/Canyon-Comms.git
cd Canyon-Comms
```

Python 3 is required. The project uses Python's standard libraries and does not require additional package installations.

## 🚀 Running the Application

### 1. Start the Server

Open a terminal in the project directory and run:

```bash
python server.py
```

The server will begin listening for incoming connections on port 5000.

### 2. Start the Graphical Client

Open another terminal and run:

```bash
python gui_client.py
```

Enter a username, select Red Team or Blue Team, and connect to the server.

### 3. Start the Terminal Client (Alternative)

To use the command-line interface instead, open another terminal and run:

```bash
python client.py
```

You can open additional client windows to connect multiple players to the same server.

## 💬 Chat Commands

| Command | Description |
|---|---|
| `/help` | Display available commands |
| `/global` | Switch to global chat |
| `/team` | Switch to team-only chat |
| `/players` | Display connected players |
| `/quit` | Disconnect from the server |

Some commands are handled directly by the graphical interface.

## 🧪 Testing and Results

Canyon Comms was tested locally using multiple simultaneous client connections.

The following functionality was successfully tested:

- TCP server startup and client connections.
- Multiple clients connecting to the server.
- Global message broadcasting.
- Team-specific message routing.
- Online player tracking.
- Client disconnection and reconnection.
- Graphical interface and chat functionality.
- Help menu and channel navigation.

These tests demonstrate the application's core networking and communication functionality.

## 📸 Screenshots and Demonstration

The `screenshots/` directory contains nine screenshots documenting the terminal and graphical interfaces.

### Server and Terminal Client

| Screenshot | Description |
|---|---|
| ![Server connections](screenshots/server-connections.webp) | Server startup and client connections |
| ![Client messaging](screenshots/client-messaging.webp) | Client messaging functionality |
| ![Terminal team chat](screenshots/terminal-team-chat.webp) | Team-based communication |
| ![Multiple players](screenshots/server-multiple-players.webp) | Multiple connected players |
| ![Terminal commands](screenshots/terminal-commands.webp) | Commands and player information |

### Graphical User Interface

| Screenshot | Description |
|---|---|
| ![GUI login](screenshots/gui-login-team-selection.webp) | Username and team selection |
| ![GUI global chat](screenshots/gui-global-chat.webp) | Graphical global chat |
| ![GUI Red selection](screenshots/gui-login-red-selected.webp) | Red team selection |
| ![GUI team channel](screenshots/gui-team-channel-help.webp) | Team channel and help interface |

## ⚠️ Current Limitations

- The server currently binds to `127.0.0.1`, limiting connections to the same computer.
- Messages are not encrypted.
- Usernames are not authenticated.
- Team channels provide message routing, not secure private communication.
- The application is intended as an educational demonstration rather than a production messaging service.

## 📅 Development History

| Date | Development |
|---|---|
| November 2026 | Initial TCP server and client implementation |
| November 2026 | Multithreading and multiple client support |
| November–December 2026 | Username and Red/Blue team functionality |
| December 2026 | Global and team messaging |
| December 2026 | Graphical multiplayer chat interface |
| December 2026 | Channel histories, notifications, and help menu |
| December 2026 | Testing screenshots and final documentation |

## 📚 References

- Python Software Foundation. *Socket Programming*. https://docs.python.org/3/library/socket.html
- Python Software Foundation. *Threading*. https://docs.python.org/3/library/threading.html
- Python Software Foundation. *Tkinter — Python Interface to Tcl/Tk*. https://docs.python.org/3/library/tkinter.html
- Git Documentation. https://git-scm.com/doc

## 👨‍💻 Developer

**Isaac Rivera**

Computer Science — Network Application Project

GitHub Repository: https://github.com/isaacr466/Canyon-Comms

## 📌 Disclaimer

Canyon Comms is an educational, fan-inspired project. It is not affiliated with the official Red vs. Blue franchise.

---

### 🔴 Red Team | Canyon Comms | Blue Team 🔵