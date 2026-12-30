import tkinter as tk
from typing import Callable


class BitEntry(tk.Frame):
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
        self._checkbutton_var = tk.BooleanVar()

        # ui
        self._label = tk.Label(self, text=label_text)  # ⓘ
        self._checkbutton = tk.Checkbutton(self, variable=self._checkbutton_var)

        # widget placement
        self._label.grid(row=3 if reversed_order else 1, column=1)
        self._checkbutton.grid(row=1 if reversed_order else 3, column=1)

        if disabled:
            self._checkbutton["state"] = "disabled"

    def get_value(self) -> bool:
        return self._checkbutton_var.get()

    def set_value(self, value: bool) -> None:
        self._checkbutton_var.set(value)

    def add_callback(self, function: Callable) -> None:
        self._checkbutton_var.trace_add("write", function)


if __name__ == "__main__":
    root = tk.Tk()
    BitEntry(root, label_text="Example widget").pack()
    BitEntry(
        root, label_text="Example widget", reversed_order=True, disabled=True
    ).pack()
    root.mainloop()
