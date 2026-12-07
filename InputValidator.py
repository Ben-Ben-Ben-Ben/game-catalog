from datetime import date
from DataspaceInfo import DataSpaceConverter


class InputValidator:
    """
    A class for containing validation methods to deal with user inputted strings. Also
    contains a method that maps header columns in the view to the method that should be
    used to validate their input.
    """
    _err = "" # a string for keeping track of the last error that happened in conversion, if any

    @staticmethod
    def header_to_validator(header: str):
        """
        returns a one paramater (value of the column) function associated with the header.

        returns none if there is no validation function or we dont need to validate input for one of them
        """
        database_title = DataSpaceConverter.header_to_database(header)
        if database_title not in DataSpaceConverter.get_database_list(): return None

        # a bit ugly but ensures each column is checked appropraitely
        if database_title in ("title",):
            return InputValidator.check_non_null
        elif database_title in ("rating",):
            return lambda x: InputValidator.check_valid_integer(x, (0,100))
        elif database_title in ("playtime", "game_id"):
            return lambda x: InputValidator.check_valid_integer(x, (0, None))
        elif database_title in ("favorite", "finished"):
            return InputValidator.check_valid_bool
        elif database_title in ("first_played",):
            return InputValidator.check_valid_date

        return None


    @staticmethod
    def check_valid_date(string: str) -> str | None:
        """
        checks if the inputted string is a valid date
        """
        # date.fromisoformat from https://stackoverflow.com/questions/16870663/how-do-i-validate-a-date-string-format-in-python
        # simple function to catch all instances of leap years, improper months, etc
        if len(string) == 0: return string # empty string is valid for our intentions
        try:
            date.fromisoformat(string)
        except ValueError:
            InputValidator._err = f"Invalid date entered. (Format: YYYY-MM-DD) | {string}"
            return None

        return string


    @staticmethod
    def check_valid_integer(string: str, between_or_greater: tuple[int, int | None] | None = None) -> int | str | None:
        """
        verifies string is a valid integer, optionally greater than (or between) one (or two) numbers. return true iff
        the string is valid. else, create an error window
        """
        if len(string) == 0: return string  # empty string is valid for our intentions
        try:
            convert = int(string)
        except ValueError:
            InputValidator._err = f"Invalid number entered | {string}"
            return None

        if between_or_greater:
            if convert < between_or_greater[0]:
                InputValidator._err = f"The number entered is too small | {convert}, minimum: {between_or_greater[0]}"
                return None
            elif between_or_greater[1] and convert > between_or_greater[1]:
                InputValidator._err = f"The number entered is too large | {convert}, maximum: {between_or_greater[1]}"
                return None

        return convert

    @staticmethod
    def check_valid_bool(string: str) -> int | None:
        """
        checks if the given string is valid. converts to an
        integer since postgress
        """
        if string in ("true", "yes", "1"):
            return 1
        elif string in ("false", "no", "0", ""):
            return 0
        InputValidator._err = f"Invalid true / false value entered | {string}"
        return None

    @staticmethod
    def check_non_null(string: str) -> str | None:
        if len(string) <= 0:
            InputValidator._err = f"Entry must be filled."
            return None
        return string

    @staticmethod
    def get_err() -> str:
        return InputValidator._err

    @staticmethod
    def get_required_headers() -> list[str]:
        """
        returns a list of headers that can be null
        """
        return [DataSpaceConverter.database_to_header("title")]
