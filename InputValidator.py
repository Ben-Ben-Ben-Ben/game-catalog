from datetime import date
import re # from https://docs.python.org/3/library/re.html + csc207 knowledge!

class InputValidator:
    """
    A class for validating the input strings of users.
    """
    _err = "" # a string for keeping track of the last error that happened in conversion, if any

    @staticmethod
    def _check_valid_string(string: str, regex: str) -> bool:
        """
        verifies string input using regex patterns. return true iff string matches regex.
        otherwise, create an error window informing the user and return false.
        INTERNAL USE ONLY! does not produce an error message.
        """
        match = re.search(regex, string)
        if match:
            return True
        else:
            return False

    @staticmethod
    def check_valid_date(string: str) -> bool:
        """
        checks if the inputted string is a valid date
        """
        # date.fromisoformat from https://stackoverflow.com/questions/16870663/how-do-i-validate-a-date-string-format-in-python
        # simple function to catch all instances of leap years, improper months, etc
        try:
            date.fromisoformat(string)
        except ValueError:
            _err = f"Invalid date entered (not in form of YYYY-MM-DD) | {string}"
            return False

        return True


    @staticmethod
    def check_valid_integer(string: str, between: tuple[int, int | None] | None = None) -> bool:
        """
        verifies string is a valid integer, optionally greater than (or between) one (or two) numbers. return true iff
        the string is valid. else, create an error window
        """
        try:
            convert = int(string)
        except ValueError:
            _err = f"Invalid number entered | {string}"
            # TODO: get the main window from the view and replace the none above
            return False

        if between:
            if convert < between[0]:
                _err = f"The number entered is too small | {convert}, minimum: {between[0]}"
                return False
            elif between[1] and convert > between[1]:
                _err = f"The number entered is too small | {convert}, maximum: {between[1]}"
                return False

        return True

    @staticmethod
    def get_err() -> str:
        return InputValidator._err
