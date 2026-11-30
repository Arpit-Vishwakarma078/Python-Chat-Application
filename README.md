# Python Chat Application
A desktop chat application that demonstrates two-way communication between a client and a server using Python socket programming. The graphical interface is built with Tkinter.
Features
Starts a server that listens for a client connection.
Connects a client to the server.
Sends messages from the client to the server.
Sends messages from the server to the client.
Displays sent and received messages in both windows.
Uses separate client-side and server-side Python files.
Uses background threads so receiving messages does not block the GUI.
Technologies
Python
Socket programming (`socket`)
Multithreading (`threading`)
Tkinter GUI (`tkinter`)
The `socket`, `threading`, and `tkinter` modules are part of the Python standard library on typical desktop Python installations. No third-party package is required for this implementation.
Project Structure
```text
PythonChatApplication-Arpit/
├── client.py
├── server.py
├── layout.py
└── main.py
```
Requirements
Python installed
Tkinter available in the Python installation
Two terminal windows (or two VS Code terminals)
Check Python:
```bash
python --version
```
Run the Application
1. Start the server first. In the first terminal, from the project folder, run:
```bash
python main.py server
```
A Server chat window opens and waits for a client.
2. Start the client. Open a second terminal in the same project folder and run:
```bash
python main.py client
```
A Client chat window opens and connects to the server.
3. Exchange messages. Type a message in either window and click Send (or press Enter). The message should appear in both chat windows.
Connection Settings
The example uses the same settings in `client.py` and `server.py`:
```python
HOST = "127.0.0.1"
PORT = 5000
```
`127.0.0.1` means the client and server run on the same computer. The port must match in both files and must not already be occupied by another application.
What Each File Does
`layout.py`: Creates the reusable Tkinter chat window, message area, input field, and Send button.
`server.py`: Creates the listening socket, accepts a client, receives messages, and sends replies.
`client.py`: Connects to the server, sends messages, and receives replies.
`main.py`: Starts either the server or client based on the command-line argument.
Troubleshooting
Connection refused: Start the server before starting the client.
Address already in use: Stop any previous server process using the same port, then try again.
Unable to connect: Confirm that `HOST` and `PORT` match in both `client.py` and `server.py`.
Tkinter import error: Check that Tkinter is installed and available in your Python environment.
Notes
This assignment version is intended for local testing on one computer.
Closing either chat window ends that side's connection.
For communication between different computers, configure the server's network address and firewall appropriately; do not use `127.0.0.1` on the remote client.
