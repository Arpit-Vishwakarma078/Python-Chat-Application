import socket
import threading

from layout import ChatWindow


HOST = "127.0.0.1"
PORT = 5000


class ChatServer:

    def __init__(self):

        self.server_socket = None
        self.client_socket = None
        self.client_file = None

        self.lock = threading.Lock()

        self.window = ChatWindow(
            "Server",
            self.send_message,
            self.close_connection
        )

        self.window.set_status("Starting server...")

        threading.Thread(
            target=self.start_server,
            daemon=True
        ).start()

    def start_server(self):

        try:
            self.server_socket = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.server_socket.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_REUSEADDR,
                1
            )

            self.server_socket.bind((HOST, PORT))

            self.server_socket.listen(1)

            self.window.set_status(
                "Waiting for client..."
            )

            self.client_socket, address = (
                self.server_socket.accept()
            )

            self.client_file = self.client_socket.makefile(
                "r",
                encoding="utf-8"
            )

            self.window.set_status("Client connected!")

            self.window.append_message(
                "Client connected successfully!"
            )

            while True:

                message = self.client_file.readline()

                if not message:
                    break

                message = message.rstrip("\n")

                self.window.append_message(
                    "Client: " + message
                )

        except OSError:
            pass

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
                        "Server: " + message
                    )

            except OSError:
                self.window.set_status("Connection lost")

    def cleanup(self):

        if self.client_file:
            self.client_file.close()
            self.client_file = None

        if self.client_socket:
            self.client_socket.close()
            self.client_socket = None

        if self.server_socket:
            self.server_socket.close()
            self.server_socket = None

        self.window.set_status("Disconnected")

    def close_connection(self):

        self.cleanup()

    def run(self):

        self.window.run()
