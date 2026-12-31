import tkinter as tk
from typing import Callable


class NibbleEntry(tk.Frame):
    def __init__(
        self,
        master=None,
        /,
        reversed_order: bool = False,
        disabled: bool = False,
        label_text: str = "",
        **kwargs,
    ) -> None:
        super().__init__(master, **kwargs)

        # variables
        self._entry_var = tk.StringVar()
        self._checkbutton_vars = [tk.BooleanVar() for _ in range(4)]

        # ui
        self._label = tk.Label(self, text=label_text)  # ⓘ
        self._entry = tk.Entry(self, textvariable=self._entry_var)
        self._checkbuttons = [
            tk.Checkbutton(self, variable=var) for var in self._checkbutton_vars
        ]

        # widget placement
        self._label.grid(row=3 if reversed_order else 1, column=1, columnspan=4)
        self._entry.grid(row=2, column=1, columnspan=4)
        for i, checkbutton in enumerate(self._checkbuttons):
            checkbutton.grid(row=1 if reversed_order else 3, column=i + 1)

        # synchronization
        self._sync_lock = False
        self._entry_var.trace_add("write", self._update_checkbuttons)
        for var in self._checkbutton_vars:
            var.trace_add("write", self._update_entry)

        self._entry_var.set("0")
        if disabled:
            for widget in self._checkbuttons + [self._entry]:
                widget["state"] = "disabled"

    def get_value(self) -> int:
        text = self._entry_var.get()
        if text == "" or not text.isdigit():
            return 0

        return min(15, max(0, int(text)))

    def set_value(self, value: int | str) -> None:
        self._entry_var.set(str(value))

    def add_callback(self, function: Callable) -> None:
        self._entry_var.trace_add("write", function)

    def _get_checkbutton_value(self) -> int:
        value, power = 0, 16
        for checkbutton_var in self._checkbutton_vars:
            value += checkbutton_var.get() * (power := power // 2)
        return value

    def _update_entry(self, *_) -> None:
        if self._sync_lock:
            return

        self._sync_lock = True
        try:
            self._entry_var.set(str(self._get_checkbutton_value()))
        finally:
            self._sync_lock = False

    def _update_checkbuttons(self, *_) -> None:
        if self._sync_lock:
            return

        self._sync_lock = True
        try:
            value = self.get_value()
            for checkbox_var in reversed(self._checkbutton_vars):
                checkbox_var.set(value % 2 != 0)
                value //= 2
        finally:
            self._sync_lock = False


if __name__ == "__main__":
    root = tk.Tk()
    NibbleEntry(root, label_text="Example widget 1").pack()
    NibbleEntry(
        root, label_text="Example widget 2", reversed_order=True, disabled=True
    ).pack()
    root.mainloop()
