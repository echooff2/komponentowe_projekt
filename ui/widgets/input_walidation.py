import tkinter as tk


class ValidatedInputMixin:
    _MAX_VALUE = 15
    _MAX_LENGTH = 2

    def _get_validation_command(self, root: tk.Misc):
        """Creates a Tkinter validation command.

            Registers the input validation callback and returns the command configuration required by the widget.

        Args:
            root: The tkinter root object.

        Returns:
            A tuple containing the registered validation command and its substitution parameters.
        """
        return (root.register(self._validate_two_digit_input), "%P")

    def _validate_two_digit_input(self, text: str) -> bool:
        """Validate input containing at most two digits.

        Empty strings are allowed to support editing.

        Args:
            text: The proposed content of the entry widget.

        Returns:
            True if the input contains zero to two digits, otherwise False.
        """
        if text == "":
            return True

        return text.isdigit() and len(text) <= self._MAX_LENGTH

    def _normalize_value(self, event: tk.Event = None) -> None:
        """Normalize the widget's content after user input.

        Values greater than 15 are replaced with 15.
        Leading zeros are removed.

        Args:
            event: The Tkinter event triggering normalization.
        """
        text = self.get()

        if text.isdigit() and int(text) > self._MAX_VALUE:
            self.after_idle(self._set_max_value)
        elif text.startswith("0"):
            self.after_idle(lambda: self.delete(0, 1))

    def _set_max_value(self) -> None:
        """Replace the widget's content with the maximum allowed value (15)."""
        self.delete(0, tk.END)
        self.insert(0, str(self._MAX_VALUE))

    def on_enter_pressed(self, event: tk.Event) -> None:
        """Print the current widget value when Enter is pressed."""
        print("Text:", self.get())


class ValidatedEntry(tk.Entry, ValidatedInputMixin):
    def __init__(self, root, frame, row: int, column: int):
        vcmd = self._get_validation_command(root)

        super().__init__(frame, width=3, validate="key", validatecommand=vcmd)

        self.grid(row=row, column=column)
        self.bind("<KeyRelease>", self._normalize_value)
        self.bind("<Return>", self.on_enter_pressed)


class ValidatedSpinbox(tk.Spinbox, ValidatedInputMixin):
    def __init__(self, root, frame, row: int, column: int):
        vcmd = self._get_validation_command(root)

        super().__init__(
            frame,
            from_=0,
            to=super()._MAX_VALUE,
            width=3,
            validate="key",
            validatecommand=vcmd,
        )

        self.grid(row=row, column=column)
        self.bind("<KeyRelease>", self._normalize_value)
        self.bind("<Return>", self.on_enter_pressed)


root = tk.Tk()
root.title("Walidacja")
root.geometry("600x360")

frame = tk.Frame(root)
frame.grid()

tk.Label(frame, text="====Entry====").grid(row=0, column=0, columnspan=3)

tk.Label(frame, text="A:", anchor="e").grid(row=1, column=0)
input1 = ValidatedEntry(root, frame, 1, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=1, column=2)

tk.Label(frame, text="B:", anchor="e").grid(row=2, column=0)
input2 = ValidatedEntry(root, frame, 2, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=2, column=2)

tk.Label(frame, text="Set:", anchor="e").grid(row=3, column=0)
input3 = ValidatedEntry(root, frame, 3, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=3, column=2)

tk.Label(frame, text="===SpinBox===").grid(row=4, column=0, columnspan=3)

tk.Label(frame, text="A:", anchor="e").grid(row=5, column=0)
input4 = ValidatedSpinbox(root, frame, 5, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=5, column=2)

tk.Label(frame, text="B:", anchor="e").grid(row=6, column=0)
input5 = ValidatedSpinbox(root, frame, 6, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=6, column=2)

tk.Label(frame, text="Set:", anchor="e").grid(row=7, column=0)
input6 = ValidatedSpinbox(root, frame, 7, 1)
tk.Label(frame, text="  0-15", anchor="w").grid(row=7, column=2)

"""
tk.Label(frame, text="A:", anchor="e").grid(row=1, column=0)

vcmd = (
    root.register(
        lambda text: validate_decimal_input(text)
    ),
    "%P"
)

entry_a = tk.Entry(
    frame,
    width=3,
    validate="key",
    validatecommand=vcmd
)
entry_a.grid(row=1, column=1)
entry_a.bind("<Return>", on_enter_pressed)

tk.Label(frame, text="  0-15", anchor="w").grid(row=1, column=2)


tk.Label(frame, text="B:").grid(row=2, column=0)

entry_b = tk.Entry(
    frame,
    width=3,
    validate="key",
    validatecommand=vcmd
)
entry_b.grid(row=2, column=1)
entry_b.bind("<Return>", on_enter_pressed)

tk.Label(frame, text="  0-15", anchor="w").grid(row=2, column=2)


tk.Label(frame, text="Set:").grid(row=3, column=0)

entry_set = tk.Entry(
    frame,
    width=3,
    validate="key",
    validatecommand=vcmd
)
entry_set.grid(row=3, column=1)
entry_set.bind("<Return>", on_enter_pressed)

tk.Label(frame, text="0-15", anchor="w").grid(row=3, column=2)
"""

root.mainloop()
