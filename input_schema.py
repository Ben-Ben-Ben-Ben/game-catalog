from error_window import ErrorWindow


class InputSchema:
    def __init__(self, numeric=False, regex="",
                 regexErrorMessage="", greaterThan=None):
        self._numbers_only = numeric
        self._regex = regex
        self._regexErrorMessage = regexErrorMessage
        self._greaterThan = greaterThan

    def check(self, rootWindow, message):
        if message == "":
            return True

        if self._numbers_only:
            try:
                number = int(message)
            except ValueError:
                ErrorWindow(rootWindow, "Please enter a whole number.")
                return False

            if self._greaterThan is not None:
                if number <= self._greaterThan:
                    ErrorWindow(rootWindow, "Number is too small.")
                    return False

        return True