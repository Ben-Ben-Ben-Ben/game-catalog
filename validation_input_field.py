import tkinter as tk


class ValidationInputField(tk.Frame):
    def __init__(self, parent, schema,
                 textAboveInput=False, label_text=""):
        super().__init__(parent)

        self._schema = schema
        self._textAboveInput = textAboveInput
        self._label_text = label_text

        label = tk.Label(self, text=self._label_text)
        self._entry = tk.Entry(self)

        if self._textAboveInput:
            label.pack()
            self._entry.pack()
        else:
            label.pack(side=tk.LEFT)
            self._entry.pack(side=tk.LEFT)

    def get_value(self):
        return self._entry.get()

    def set_value(self, value):
        self._entry.delete(0, tk.END)
        self._entry.insert(0, value)

    def validate(self):
        value = self.get_value()
        result = self._schema.check(self, value)
        return result