class DataSpaceConverter:
    """
    A class to get info about the columns in the database or the columns in the view.
    Permits conversion from the names of headers from the view to the columns
    of the database (and vice-versa).

    The names of the headers (or columns) in the gui layer contain extra words,
    spaces or capitals that are not present in the database representation.
    """

    _database_to_header= {
        "game_id": "Game ID",
        "title": "Title",
        "rating": "Rating (0-100)",
        "review": "Text Review",
        "first_played": "Date First Played",
        "playtime": "Playtime (Hours)",
        "favorite": "Favorite",
        "finished": "Finished",
        "platform": "Owned on",
        "genre": "Genre"
    }

    _header_to_database  = {v: k for k, v in _database_to_header.items()} # invert the above
    # above from https://stackoverflow.com/questions/483666/reverse-invert-a-dictionary-mapping
    # works b/c database_to_header is 1-1

    @staticmethod
    def get_header_list() -> list[str]:
        """ return the list of column names in the view"""
        return list(DataSpaceConverter._header_to_database.keys())

    @staticmethod
    def get_database_list():
        """ return the list of column names in the database"""
        return list(DataSpaceConverter._database_to_header.keys())

    @staticmethod
    def database_to_header(attribute: str) -> str:
        """
        convert a database attribute to its header name.
        Empty str returned if attribute is not valid
        """
        try:
            return DataSpaceConverter._database_to_header[attribute]
        except KeyError:
            return ""

    @staticmethod
    def header_to_database(header: str):
        """
        convert a view header column to its database name.
        Empty str returned if attribute is not valid
        """
        try:
            return DataSpaceConverter._header_to_database[header]
        except KeyError:
            return ""
