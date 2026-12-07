import sqlite3
from pathlib import Path #https://www.geeksforgeeks.org/python/check-if-a-file-exists-in-python/
from DataspaceInfo import DataSpaceConverter


# SQL constants
CREATE_DATABASE = """
CREATE TABLE IF NOT EXISTS game_data(
game_id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
rating INTEGER CHECK (rating >= 0 AND rating <= 100),
review TEXT,
first_played TEXT,
playtime INTEGER CHECK (playtime >= 0),
favorite INTEGER CHECK (favorite == 1 or favorite == 0) DEFAULT 0 NOT NULL,
finished INTEGER CHECK (finished == 1 or finished == 0) DEFAULT 0 NOT NULL,
platform TEXT,
genre TEXT
);"""
INSERT_ROW = "INSERT INTO game_data VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?);"
GET_ROWS = "SELECT * FROM game_data;"
DELETE_ROW = "DELETE FROM game_data WHERE game_id=?;"
UPDATE_ROW_BASE = "UPDATE game_data SET !COLNAME! = ? WHERE game_id= ? ;"
FILTER_ROW_BASE = "SELECT * FROM game_data WHERE !COLNAME! !SYMBOL! ? ;"
# you can only set values with the .execute method. in this case
# we check to see that the column name provided is valid
# and then replace !COLNAME! with what we found
#   might not be the greatest way to do this but oh well

valid_columns = DataSpaceConverter.get_database_list()

class PersistenceHandler:
    """
    A singleton class that handles the saving and loading of data using
    a database.

    Do not make an instance of this class. Simply call its methods.
    """

    # some static vars. we do not want this class to be instantiated (singleton)
    _connection = None
    _cursor = None
    _saved_err = "An unknown error occurred. Please try relaunching the program."

    @staticmethod
    def _check_database_started() -> bool:
        """
        Sanity checking function to ensure the cursor exists for the database.
        """
        # we do not want to continue if for some reason the database connection was not set up correctly...
        if not (PersistenceHandler._connection or PersistenceHandler._cursor):
            _saved_err = "Error: The database has not been connected properly."
            return False
        return True

    @staticmethod
    def initialize_database():
        """
        CALL THIS BEFORE USING ANY OTHER METHOD OF THIS CLASS!
        Creates the database iff it does not exist. By default, it is created in the
        data directory.
        """
        create = True

        if Path("data/game_data.db").exists():
           create = False

        PersistenceHandler._connection = sqlite3.connect("data/game_data.db")
        PersistenceHandler._cursor = PersistenceHandler._connection.cursor()

        if create:
            PersistenceHandler._cursor.execute(CREATE_DATABASE)

    @staticmethod
    def load_data() -> list[tuple] | None:
        """
        Loads data from the database. Returns the request result
        or None if there was an error.
        """
        if not PersistenceHandler._check_database_started(): return None
        PersistenceHandler._cursor.execute(GET_ROWS)
        all_rows = PersistenceHandler._cursor.fetchall()
        return all_rows

    @staticmethod
    def filter_rows(header: str, symbol: str, new_value: str) -> list[tuple] | None:
        """
        returns all rows where header meets some criteria
        """
        if not PersistenceHandler._check_database_started(): return None

        if symbol not in (">=", "=", "<="):
            PersistenceHandler._saved_err = "Error: Invalid comparison symbol."
            return None

        db_attr = DataSpaceConverter.header_to_database(header)
        if db_attr == "":
            PersistenceHandler._saved_err = "Error: Invalid header provided."
            return None

        command = FILTER_ROW_BASE.replace("!COLNAME!", db_attr).replace("!SYMBOL!", symbol)
        PersistenceHandler._cursor.execute(command, (new_value,))
        filtered_rows = PersistenceHandler._cursor.fetchall()

        return filtered_rows


    @staticmethod
    def update_row(row_id: int, header: str, new_value: str) -> bool:
        """
        Updates a row with the given row id, setting the column's (header's) value
        to new value.
        returns False if there is an error.
        """
        if not PersistenceHandler._check_database_started(): return False

        db_attr = DataSpaceConverter.header_to_database(header)
        if db_attr == "game_id":
            PersistenceHandler._saved_err = "Error: Cannot change the ID of a game once set."
            return False
        elif db_attr == "":
            PersistenceHandler._saved_err = f"Error: Attempt to convert unknown header: {header}"
            return False

        if not db_attr in valid_columns:
            PersistenceHandler._saved_err = f"Error: Attribute does not appear in the database: {db_attr}"
            return False

        command = UPDATE_ROW_BASE.replace("!COLNAME!",db_attr)

        PersistenceHandler._cursor.execute(command, (new_value, str(row_id)))
        PersistenceHandler._connection.commit()

        return True

    @staticmethod
    def save_row(data:dict[str:str]) -> bool:
        """
        Save a row of data. data is a dict where {header: value}.
        Return true iff datasaving completes successfully,
        otherwise return false.
        """
        if not PersistenceHandler._check_database_started(): return False

        non_null_atr = ["game_id", "title", "favorite", "finished"]
        # above should be empty on loop end

        # here we are converting all the headers in the tree to their database names,
        # catching any errors along the way
        to_save = {}
        for attribute, value in data.items():
            col = DataSpaceConverter.header_to_database(attribute)

            if col == "":
                PersistenceHandler._saved_err = f"Error: Attempt to convert unknown header: {attribute}"
                return False
            elif col in non_null_atr:
                non_null_atr.remove(col)

            to_save[col] = value

        if len(non_null_atr) > 0:
            missing = [DataSpaceConverter.database_to_header(conv) for conv in non_null_atr]
            # we want to convert the missing columns back to header names if the input is displayed.

            PersistenceHandler._saved_err = f"Error: Missing non-null attributes: {str(missing)}"
            return False

        # loop through valid columns and load their desired values into saved_attrs,
        # nulling any optional parameters that werent filled
        saved_attrs = []
        for attribute in DataSpaceConverter.get_database_list():
            value = to_save.get(attribute)
            saved_attrs.append(value)
            # ^ lost ~30 mins of my life because at first i was checking if (value) which is false for 0. love python.

        # since the database list is in the exact order that we defined
        # our table, positional arguments are fine!
        # insert into the table, use an execute statement to prevent sql injection

        PersistenceHandler._cursor.execute(INSERT_ROW, tuple(saved_attrs))
        PersistenceHandler._connection.commit()
        return True

    @staticmethod
    def delete_row(row_id: int) -> bool:
        """
        Deletes a row with the specified row id. returns false if
        there was an error.
        """
        if not PersistenceHandler._check_database_started(): return False

        PersistenceHandler._cursor.execute(DELETE_ROW, (row_id,))
        PersistenceHandler._connection.commit()
        return True

    @staticmethod
    def shut_down():
        """
        Properly exit all connections and shut down the database.
        """

        # if the database wasnt started we dont have to close it
        if PersistenceHandler._check_database_started():
            PersistenceHandler._connection.close()

    @staticmethod
    def get_err() -> str:
        """
        Returns the most recent stored error or an empty string otherwise.
        """
        # this function is here to separate database logic from window logic.
        # in this way, we can just call this method to get the error and handle
        # the display in another class.
        return PersistenceHandler._saved_err
