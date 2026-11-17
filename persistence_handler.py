import sqlite3
from pathlib import Path #https://www.geeksforgeeks.org/python/check-if-a-file-exists-in-python/

from error_window import ErrorWindow #TODO probably display error if database conenction isnt working

CREATE_DATABASE = """
CREATE TABLE IF NOT EXISTS game_data(
game_id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
rating INTEGER CHECK (rating BETWEEN 0 AND 100),
first_played TEXT,
playtime INTEGER CHECK (rating >= 0),
favorite INTEGER CHECK (favorite == 1 or favorite == 0) DEFAULT 0 NOT NULL,
finished INTEGER CHECK (finished == 1 or finished == 0) DEFAULT 0 NOT NULL,
platforms TEXT,
Genre TEXT
);"""
INSERT_ROW = ""
UPDATE_ROW = ""

class PersistenceHandler:
    """
    A singleton class that handles the saving and loading of data using
    a database.
    """

    # some static vars. we do not want this class to be instantiated
    _connection = None
    _cursor = None

    @staticmethod
    def _check_database_started() -> bool:
        """
        Sanity checking function to ensure the cursor exists for the database
        """
        # we do not want to continue if for some reason the database connection was not set up correctly...
        if not (PersistenceHandler._connection or PersistenceHandler._cursor):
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
    def load_data(self, data_to_load: list[str]) -> list:
        """
        Loads some data from an SQL query. Returns the request result.
        """
        pass

    @staticmethod
    def save_row(update:bool, row: list):
        """
        Saves a row of data to the database. Inserts a row iff update is false,
        otherwise updates an existing one
        """
        pass

    @staticmethod
    def shut_down():
        """properly exit all connections and shut down the database."""
        if PersistenceHandler._check_database_started():
            PersistenceHandler._connection.close()


# TODO temp line to test
PersistenceHandler.initialize_database()
