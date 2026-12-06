from tkinter import Label, Button, Text, Entry, Frame

from DataDisplay import DataDisplay
# although i have tried to separate the controller and view as much as possible,
# this is still needed for popup windows

from DataspaceInfo import DataSpaceConverter
from InputValidator import InputValidator
from error_window import ErrorWindow
from PersistenceHandler import PersistenceHandler as m
from popup_window import PopupWindow


#from view import View # cannot actually do this since it results in a circular dependency


class Controller:
    """
    A class that facilitates the communication between the VIEW
    and MODEL (persistence) of the application.
    """

    def __init__(self):
        self.highest_id = 0

    def fetch_rows(self, v:"View"):
        """
        fetch all rows in the database and display them in the view
        """
        loaded = m.load_data()
        if loaded is None:
            ErrorWindow(v.root, m.get_err())

        for row in loaded:
            v.get_dataview().create_row(row)
            if row[0] > self.highest_id:
                self.highest_id = row[0]

    def update_row(self, v: "View"): #row_id: int, header: str, value: str):
        """
        prompt the user to update the row. save the data to the database,
        and adjust view elements as necessary.
        """
        window = PopupWindow(v.root)
        window.title("Update Entry")

        dataview = v.get_dataview()


    def delete_row(self, v): #row_id: int):
        """
        remove a row from the database. remove the affected row from the view.
        """
        window = PopupWindow(v.root)
        window.title("Update Entry")

        dataview = v.get_dataview()
        container = Frame(window)

        l = Label(container, text="ID of game to delete: ")
        l.pack(side="left")
        e = Entry(container)
        e.pack(side="right")
        container.pack(fill="x")

        def deleteandclose():
            # below is fine to do since all ids are greater than or equal to 0
            id_str = InputValidator.check_non_null(e.get())
            if id_str is None:
                ErrorWindow(v.root, "The provided ID cannot be empty.")
                return

            id_num = InputValidator.check_valid_integer(id_str, (0, None))
            if id_num is None:
                ErrorWindow(v.root, "The provided ID is not a valid number.")
                return

            item_num = dataview.row_exists(id_num)
            if item_num is None:
                ErrorWindow(v.root, "No row has the provided ID.")
                return

            if not m.delete_row(id_num):
                ErrorWindow(window, "Data Deletion Error: " + m.get_err())
                return
            dataview.clear_row(id_num)
            window.destroy()

        but = Button(window, text="Delete", command=deleteandclose)
        but.pack()




    def insert_row(self, v:"View"): #data:dict[str:str]):
        """
        insert a new entry into the database. update the view as appropriate.
        """
        window = PopupWindow(v.root)
        window.title("New Entry")

        l = Label(window,text="'*' Indicates a required field.")
        l.pack(fill="x")

        dataview = v.get_dataview()
        saved_entries = {} # saves entries: {header: entry}

        for header in DataSpaceConverter.get_header_list():
            if header == "Game ID": continue # we dont want the user inputting their own game id

            container = Frame(window)
            cc= ""
            if header in InputValidator.get_required_headers():
                cc = "*"

            l = Label(container, text= cc+header+": ")
            l.pack(side="left")
            e = Entry(container)
            e.pack(side="right")
            window.add_child_widget(container, {"fill":"x"})
            saved_entries[header] = e

        # function for when the save button is pressed
        def validateandclose():
            insert_id = self.highest_id + 1
            saved_err = "" # display EVERY error back to the user so they can fix all of them

            value_dict = {"Game ID": insert_id} # since we skipped making entries for these
            value_list = [insert_id]
            for col_name in saved_entries: # convert to values in order to use in functions
                value = saved_entries[col_name].get() # fetch text input from entry

                validator = InputValidator.header_to_validator(col_name)
                if validator:
                    value = validator(value) # value is updated to its new value
                    if value is None: # this indicates an error
                        saved_err += f"\nInput error for the '{col_name}' field: {InputValidator.get_err()}"

                if len(saved_err) > 0: # dont do any more work this loop but still process errors with other inputs if they appear
                    continue

                # if a value wasnt entered and it can be null, convert it to None
                if value == "":
                    value = None

                value_list.append(value)
                value_dict[col_name] = value

            if len(saved_err) > 0:
                ErrorWindow(window, "Error(s) Found:" + saved_err)
                return

            if not m.save_row(value_dict):
                ErrorWindow(window,"Data Storage Error: " + m.get_err())
                return
            dataview.create_row(value_list)

            self.highest_id = insert_id
            window.destroy()

        but = Button(window, text="Save", command=validateandclose)
        window.add_child_widget(but, {"fill":"x"})


    def apply_filter(self, v): #header: str, filter_func):
        """
        filter each row in the database by using filter_func on the values
        in header. display the results in the view.
        """
        pass
