import tkinter as tk


class PopupWindow(tk.Toplevel):
    def __init__(self, rootWindow):
        super().__init__(rootWindow)

        self.focus_set()
        self.grab_set()

    def add_child_widget(self, widget, packing):
        widget.pack(**packing)