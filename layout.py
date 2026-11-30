import tkinter as tk
from tkinter import scrolledtext


class ChatWindow:

    def __init__(self, title, on_send, on_close):

        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry("400x500")

        self.on_send = on_send
        self.on_close = on_close

        # Chat heading
        heading = tk.Label(
            self.root,
            text=title,
            font=("Arial", 16, "bold")
        )
        heading.pack(pady=10)

        # Connection status
        self.status = tk.Label(
            self.root,
            text="Connecting...",
            fg="blue"
        )
        self.status.pack()

        # Chat message area
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            width=45,
            height=20,
            state="disabled"
        )
        self.chat_area.pack(padx=10, pady=10)

        # Message input box
        self.message_entry = tk.Entry(
            self.root,
            width=35
        )
        self.message_entry.pack(pady=5)

        self.message_entry.bind(
            "<Return>",
            self.send_message
        )

        # Send button
        send_button = tk.Button(
            self.root,
            text="Send",
            command=self.send_message
        )
        send_button.pack(pady=5)

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_window
        )

    def send_message(self, event=None):

        message = self.message_entry.get().strip()

        if message:
            self.on_send(message)
            self.message_entry.delete(0, tk.END)

    def append_message(self, message):

        self.root.after(
            0,
            self._append_message,
            message
        )

    def _append_message(self, message):

        self.chat_area.config(state="normal")

        self.chat_area.insert(
            tk.END,
            message + "\n"
        )

        self.chat_area.config(state="disabled")
        self.chat_area.see(tk.END)

    def set_status(self, message):

        self.root.after(
            0,
            self.status.config,
            {"text": message}
        )

    def close_window(self):

        self.on_close()
        self.root.destroy()

    def run(self):

        self.root.mainloop()
