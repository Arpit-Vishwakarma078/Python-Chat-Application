import socket
import threading

from layout import ChatWindow


HOST = "127.0.0.1"
PORT = 5000


class ChatClient:

    def __init__(self):

        self.client_socket = None
        self.server_file = None

        self.lock = threading.Lock()

        self.window = ChatWindow(
            "Client",
            self.send_message,
            self.close_connection
        )

        self.window.set_status("Connecting to server...")

        threading.Thread(
            target=self.connect_server,
            daemon=True
        ).start()

    def connect_server(self):

        try:
            self.client_socket = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.client_socket.connect((HOST, PORT))

            self.server_file = self.client_socket.makefile(
                "r",
                encoding="utf-8"
            )

            self.window.set_status("Connected to server!")

            self.window.append_message(
                "Connected successfully!"
            )

            while True:

                message = self.server_file.readline()

                if not message:
                    break

                message = message.rstrip("\n")

                self.window.append_message(
                    "Server: " + message
                )

        except OSError:
            self.window.set_status(
                "Unable to connect to server"
            )

        finally:
            self.cleanup()

    def send_message(self, message):

        with self.lock:

            try:
                if self.client_socket:

                    self.client_socket.sendall(
                        (message + "\n").encode("utf-8")
                    )

                    self.window.append_message(
                        "Client: " + message
                    )

            except OSError:
                self.window.set_status("Connection lost")

    def cleanup(self):

        if self.server_file:
            self.server_file.close()
            self.server_file = None

        if self.client_socket:
            self.client_socket.close()
            self.client_socket = None

        self.window.set_status("Disconnected")

    def close_connection(self):

        self.cleanup()

    def run(self):

        self.window.run()
