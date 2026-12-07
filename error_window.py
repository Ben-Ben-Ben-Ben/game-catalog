import tkinter as tk
from popup_window import PopupWindow


class ErrorWindow(PopupWindow):
    def __init__(self, rootWindow, message):
        super().__init__(rootWindow)

        self.title("Input Error")

        label = tk.Label(self, text=message)
        self.add_child_widget(label, {"padx": 15, "pady": 10})

        button = tk.Button(self, text="OK", command=self.destroy)
        self.add_child_widget(button, {"pady": 5})
