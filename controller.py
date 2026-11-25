class Controller:
    """
    A class that facilitates the communication between the VIEW
    and MODEL (persistence) of the application.
    """

    def __init__(self, model, view):
        self._model = model
        self._view = view

    def fetch_rows(self):
        """
        fetch all rows in the database and display them in the view
        """
        pass

    def update_row(self, row_id: int, header: str, value: str):
        """
        prompt the user to update the row. save the data to the database,
        and adjust view elements as necessary.
        """
        pass

    def delete_row(self, row_id: int):
        """
        remove a row from the database. remove the affected row from the view.
        """
        pass

    def insert_row(self, data:dict[str:str]):
        """
        insert a new entry into the database. update the view as appropriate.
        data contains ONLY the headers that were filled in (do not include nulls).
        data = {header: value}
        """
        pass

    def apply_filter(self, header: str, filter_func):
        """
        filter each row in the database by using filter_func on the values
        in header. display the results in the view.
        """
        pass

    def check_valid_string(self, string:str, regex:str) -> bool:
        """
        verifies string input using regex patterns. return true iff string matches regex.
        otherwise, create an error window informing the user and return false
        """
        pass

    def check_valid_integer(self, string:str, greater_than:int|None = None) -> bool:
        """
        verifies string is a valid integer, optionally greater than some number. return true iff
        the string is valid. else, create an error window
        """
        pass
