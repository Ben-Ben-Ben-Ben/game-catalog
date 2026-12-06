import tkinter as tk
from tkinter import ttk
from popup_window import PopupWindow


class View:

    def __init__(self, root):
        self.root = root

    def start(self):
        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(side="left", fill="y")

        self.add_button = tk.Button(self.menu_frame, text="Add")
        self.add_button.pack(fill="x")

        self.delete_button = tk.Button(self.menu_frame, text="Delete")
        self.delete_button.pack(fill="x")

        self.filter_button = tk.Button(self.menu_frame, text="Filter")
        self.filter_button.pack(fill="x")
        
        self.data_view = DataView(self.root)
        # place the widget in the window and allow it to expand horizontally and vertically
        self.data_view.pack(fill="both", expand=True)
    
    def set_controller(self, controller):
        self.data_view.controller = controller


class DataView(ttk.Treeview):

    def __init__(self, parent):
        super().__init__(parent, show="headings")

        self.rowlist = None
        self.column_name = None
        self.controller = None
        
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
            "Favorite": 75,
            "Finished": 75,
            "Owned on": 125,
            "Genre": 125
        }

        # Create each heading and configure its width
        for column in self.column_name:
            self.heading(column, text=column)
            self.column(column, width=column_widths.get(column, 100))

    def create_row(self, row: list[str]):
        # raises an exception if the user attempts to create a row with no existing headers.
        if self.column_name is None:
            raise ValueError("Column headers have not been created yet")
        
        #raises an exception if they insert a # of rows than isnt equal to the # of columns
        if len(row) != len(self.column_name):
            raise ValueError("Row length doesn't match the column length")
        
        # inserts the row and returns a id for that row
        item_id = self.insert("", "end", values = row)
        
        if self.rowlist is None:
            self.rowlist = []
            
        # appends the id that refers to the row to rowlist
        self.rowlist.append(item_id)

    def clear_all_rows(self):
        # iterates through each row in rowlist and clears it
        if self.rowlist is not None:
            for row in self.rowlist:
                self.delete(row)
                
        self.rowlist = None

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