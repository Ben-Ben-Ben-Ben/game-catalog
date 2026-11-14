class InputSchema:
    def __init__(self, numeric=False, regex="",
                 regexErrorMessage="", greaterThan=None):
        self._numbers_only = numeric
        self._regex = regex
        self._regexErrorMessage = regexErrorMessage
        self._greaterThan = greaterThan

    def check(self, rootWindow, message):
        pass