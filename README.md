
# 🔴 Canyon Comms 🔵

### Red vs. Blue Inspired Multiplayer Communication System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Protocol](https://img.shields.io/badge/Protocol-TCP-green)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## 📖 Project Overview

Canyon Comms is a multiplayer network communication
application inspired by Red vs. Blue.

The application allows multiple users to connect to a
central server, select a team, and communicate in real
time through global and team-specific chat channels.

This project was developed as a final course project
to demonstrate practical computer networking concepts.

## 🎯 Project Objectives

- Implement a functional client-server architecture.
- Establish reliable communication using TCP sockets.
- Support multiple simultaneous client connections.
- Implement multithreading and message routing.
- Create an interactive gaming-inspired experience.
- Demonstrate real-world network communication concepts.

## 🎮 Features

### Completed

- [x] TCP client-server communication
- [x] Multithreaded server
- [x] Multiple simultaneous connections
- [x] Custom usernames
- [x] Red and Blue team selection
- [x] Global chat
- [x] Team-only chat
- [x] Message timestamps
- [x] Online player list
- [x] Connection and disconnection notifications
- [x] Interactive chat commands

### Planned

- [ ] Graphical user interface
- [ ] Gaming-inspired visual design
- [ ] Sound notifications
- [ ] Additional interactive commands
- [ ] Improved connection handling
- [ ] Network testing across separate devices
- [ ] Final documentation

## 🌐 Network Architecture

Canyon Comms uses a centralized client-server model.

```mermaid
flowchart TD
    S["Canyon Comms Server<br>TCP Port 5000"]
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

The current implementation uses localhost for
development and testing.

### Communication Flow

1. The server listens for incoming TCP connections.
2. A client connects to the server.
3. The client submits a username and team selection.
4. The server creates a thread to handle the client.
5. The client sends messages to the server.
6. The server routes messages to the appropriate users.
7. Connected clients receive messages in real time.

## 🛠️ Technologies Used

- Python
- TCP/IP
- Python Socket Library
- Python Threading Library
- Git and GitHub
- Visual Studio Code

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/isaacr466/Canyon-Comms.git
cd Canyon-Comms
```

Python 3 is required. The current implementation
does not require external Python packages.

## 🚀 Running the Application

### Start the Server

Open a terminal and run:

```bash
python server.py
```

### Start a Client

Open another terminal and run:

```bash
python client.py
```

Enter a username and select either Red Team or
Blue Team.

Open additional terminals to connect more players.

## 💬 Chat Commands

| Command | Description |
|---|---|
| /help | Display available commands |
| /global | Switch to global chat |
| /team | Switch to team-only chat |
| /players | Display connected players |
| /quit | Disconnect from the server |

## 🧪 Testing

The application has been tested locally with
multiple simultaneous client connections.

Successful tests include:

- Client-server connection
- Multiple connected players
- Global message broadcasting
- Team-specific message routing
- Online player commands
- Client disconnection

## 📸 Demonstration

Development screenshots have been captured
showing successful multiplayer communication,
server activity, and team-specific messaging.

Additional screenshots will be included as
development continues.

## ⚠️ Current Limitations

- Currently configured for localhost communication.
- Messages are not encrypted.
- Usernames are not authenticated.
- Team channels provide message routing rather
  than secure private communication.

## 📅 Development Roadmap

| Date | Development Goal | Status |
|---|---|---|
| November 20, 2026 | TCP multiplayer networking | Completed |
| December 4, 2026 | Red and Blue team system | Completed |
| December 5, 2026 | Graphical user interface | Planned |
| December 5, 2026 | Interactive features | Planned |
| December 6, 2026 | Reliability and testing | Planned |
| December 6, 2026 | Final documentation | Planned |

## 📚 References

- Python Software Foundation. Socket programming.
  https://docs.python.org/3/library/socket.html

- Python Software Foundation. Threading.
  https://docs.python.org/3/library/threading.html

- Git Documentation.
  https://git-scm.com/doc

## 👨‍💻 Developer

Isaac Rivera

Computer Science — Final Network Application Project

## 📌 Disclaimer

This is an educational, fan-inspired project.
It is not affiliated with the official Red vs. Blue
franchise.

---

### 🔴 Red Team | Canyon Comms | Blue Team 🔵
