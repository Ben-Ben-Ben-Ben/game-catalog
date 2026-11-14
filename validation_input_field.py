import tkinter as tk


class ValidationInputField(tk.Frame):
    def __init__(self, parent, schema,
                 textAboveInput=False, label_text=""):
        super().__init__(parent)
        self._schema = schema
        self._textAboveInput = textAboveInput
        self._label_text = label_text

    def get_value(self):
        pass

    def set_value(self, value):
        pass

    def validate(self):
        pass