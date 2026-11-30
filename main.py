import sys

from server import ChatServer
from client import ChatClient


def main():

    if len(sys.argv) != 2:

        print("Usage:")
        print("python main.py server")
        print("python main.py client")

        return

    role = sys.argv[1].lower()

    if role == "server":

        app = ChatServer()
        app.run()

    elif role == "client":

        app = ChatClient()
        app.run()

    else:

        print("Invalid choice!")
        print("Choose server or client.")


if __name__ == "__main__":
    main()
