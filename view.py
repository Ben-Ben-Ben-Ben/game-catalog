import tkinter as tk
from tkinter import ttk
from popup_window import PopupWindow
from DataDisplay import DataDisplay
from DataspaceInfo import DataSpaceConverter
from controller import Controller


class View:

    def __init__(self, root, controller: Controller):
        self.root = root
        self.controller = controller
        self.data_view = DataDisplay(self.root)
        self.data_view.view = self

        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(side="left", fill="y", padx=(5,5))

        info1 = tk.Label(self.menu_frame, text="Game Review Board")
        info1.pack(fill="x")

        info2 = tk.Label(self.menu_frame, text = "To update an entry:\n1. Select a row\n2. Click a value\n\n(Cannot edit IDs!)")
        info2.pack(fill="x")


        self.add_button = tk.Button(self.menu_frame, text="Add", command=lambda: self.controller.insert_row(self))
        self.add_button.pack(fill="x")

        self.delete_button = tk.Button(self.menu_frame, text="Delete", command=lambda: self.controller.delete_row(self))
        self.delete_button.pack(fill="x")

        self.filter_button = tk.Button(self.menu_frame, text="Filter", command=lambda: self.controller.apply_filter(self))
        self.filter_button.pack(fill="x")

        self.quit_button = tk.Button(self.menu_frame, text="Quit", command=lambda: self.root.quit())
        self.quit_button.pack(fill="x",side="bottom")

        # place the widget in the window and allow it to expand horizontally and vertically
        self.data_view.pack(fill="both", expand=True)

        self.data_view.create_header(DataSpaceConverter.get_header_list())
    
    def set_controller(self, controller):
        self.data_view.controller = controller

    def get_dataview(self) -> DataDisplay:
        return self.data_view
