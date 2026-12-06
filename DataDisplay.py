import tkinter as tk
from tkinter import ttk
from popup_window import PopupWindow
from DataspaceInfo import DataSpaceConverter

class DataDisplay(ttk.Treeview):

    def __init__(self, parent):
        super().__init__(parent, show="headings")

        self.rowlist = []
        self.column_name = None
        self.controller = None

        # scrollbar setup
        # these will be parented to the window first since we dont pack the dataview
        # until later on

        # horizontal
        self.h_scroll = ttk.Scrollbar(parent, orient="vertical", command=self.yview)
        self.configure(yscrollcommand=self.h_scroll.set)
        self.h_scroll.pack(side="right", fill="y")

        # vertical
        self.v_scroll = ttk.Scrollbar(parent, orient="horizontal", command=self.xview)
        self.configure(xscrollcommand=self.v_scroll.set)
        self.v_scroll.pack(side="bottom", fill="x")

        self.bind("<Button-1>", self.cell_clicked)

    def create_header(self, row: list[str]):
        # store a copy of row for other methods to access later
        self.column_name = row.copy()
        # configure our existing treeview
        self.configure(columns=self.column_name)

        # TODO store size of each column and set it

        # loop through every column name and create a heading
        for column in self.column_name:
            self.heading(column, text=column)

    def row_exists(self, id: int) -> str | None:
        for row in self.rowlist:
            if self.item(row)['values'][0] == id:
                return row
        return None

    def create_row(self, row: list[str]):
        # inserts the row and returns a id for that row
        item_id = self.insert("", "end", values=row)
        # appends the id that refers to the row to rowlist
        self.rowlist.append(item_id)

    def clear_row(self, id: int):
        for row in self.rowlist:
            if self.item(row)['values'][0] == id:
                self.delete(row)
                return

    def clear_all_rows(self):
        # iterates through each row in rowlist and clears it
        for row in self.rowlist:
            self.delete(row)
        self.rowlist = []

    def replace_row(self, id: str):
        pass

    def cell_clicked(self, event):
        # makes sure the user clicked a data cell
        region = self.identify_region(event.x, event.y)

        if region != "cell":
            return

        # identifies the row and column
        row_id = self.identify_row(event.y)
        column_id = self.identify_column(event.x)

        # gets the index of the column by slicing the id and minus one for lists 0 indexing
        column_index = int(column_id[1:]) - 1
        column_name = self.column_name[column_index]

        # prevents the user from editing the database id
        if column_name == "Game ID":
            return
        # retrieve the value of the clicked cell
        value = self.set(row_id, column_name)
        game_id = int(self.set(row_id, "Game ID"))

        if self.controller is not None:
            popup = PopupWindow(self.master)
            popup.title("Edit Cell")

            entry = tk.Entry(popup)
            entry.insert(0, value)
            popup.add_child_widget(entry, {"padx": 15, "pady": 10})

            def save_value():
                new_value = entry.get()
                self.controller.update_row(game_id, column_name, new_value)
                popup.destroy()

            save_button = tk.Button(popup, text="Save", command=save_value)
            popup.add_child_widget(save_button, {"pady": 5})
