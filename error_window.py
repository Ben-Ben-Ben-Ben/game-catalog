from popup_window import PopupWindow


class ErrorWindow(PopupWindow):
    def __init__(self, rootWindow, message):
        super().__init__(rootWindow)
        self._message = message