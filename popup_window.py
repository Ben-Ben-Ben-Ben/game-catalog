import tkinter as tk


class PopupWindow(tk.Toplevel):
    def __init__(self, rootWindow):
        super().__init__(rootWindow)