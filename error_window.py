import tkinter as tk
from popup_window import PopupWindow


class ErrorWindow(PopupWindow):
    def __init__(self, rootWindow, message):
        super().__init__(rootWindow)
        self._message = message

        self.title("Input Error")

        label = tk.Label(self, text=self._message)
        label.pack(padx=15, pady=10)

        button = tk.Button(self, text="OK", command=self.destroy)
        button.pack(pady=5)