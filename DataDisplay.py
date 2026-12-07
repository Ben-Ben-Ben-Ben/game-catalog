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
        self.view = None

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

        # Define the starting width of each column
        column_widths = {
            "Game ID": 75,
            "Title": 250,
            "Rating": 75,
            "Date First Played": 125,
            "Playtime (Hours)": 125,
            "Review": 250,
            "Favorite": 75,
            "Finished": 75,
            "Owned on": 125,
            "Genre": 125
        }

        # loop through every column name and create a heading
        for column in self.column_name:
            self.heading(column, text=column)
            self.column(column, width=column_widths.get(column, 100))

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
        for row_id in self.rowlist:
            if self.item(row_id)["values"][0] == id:
                self.delete(row_id)
                self.rowlist.remove(row_id)
                return

    def clear_all_rows(self):
        # iterates through each row in rowlist and clears it
        for row_id in self.rowlist:
            self.delete(row_id)
        self.rowlist = []

    def update_row(self, id: int, header: str, value: str):
        for row_id in self.rowlist:
            vals = list(self.item(row_id)["values"]) # need to convert to list
            if vals[0] == id:
                # since the columns always appear in the same order as in the dataspaceinfo,
                # we can just get the index of the header in that list
                vals[DataSpaceConverter.get_header_list().index(header)] = value
                self.item(row_id, values=vals) # reinsert back into tree at same position
                return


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
            self.controller.update_row(self.view, game_id, value, column_name)
