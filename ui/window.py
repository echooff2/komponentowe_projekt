import tkinter as tk
from tkinter import PhotoImage
from .widgets.nibble_entry import NibbleEntry
from .widgets.bit_entry import BitEntry
from typing import Callable
from pathlib import Path


class ALUWindow(tk.Frame):
    def __init__(self, master=None, /, inner_padx=10, inner_pady=150, **kwargs):
        super().__init__(master, **kwargs)
        self._create_widgets()
        self._grid_widgets(inner_padx, inner_pady)
        self._create_image()

    def _create_widgets(self) -> None:
        # frames
        self._top_row = tk.Frame(self)
        self._bottom_row = tk.Frame(self)

        # top ui
        self._input_a = NibbleEntry(self._top_row, label_text="Input A")
        self._input_b = NibbleEntry(self._top_row, label_text="Input B")
        self._carry_in = BitEntry(self._top_row, label_text="Carry in")
        self._mode = BitEntry(self._top_row, label_text="Mode")
        self._select = NibbleEntry(self._top_row, label_text="Select")

        # bottom ui
        self._output = NibbleEntry(
            self._bottom_row, label_text="Output", reversed_order=True, disabled=True
        )
        self._carry_out = BitEntry(
            self._bottom_row, label_text="Carry out", reversed_order=True, disabled=True
        )

    def _grid_widgets(self, inner_padx: int, inner_pady: int) -> None:
        # frames
        self._top_row.grid(row=1, column=1, pady=(0, inner_pady))
        self._bottom_row.grid(row=2, column=1, pady=(inner_pady, 0))

        # top ui
        self._carry_in.grid(row=1, column=1, sticky="S", padx=(0, inner_padx))
        self._input_a.grid(row=1, column=2, padx=inner_padx)
        self._input_b.grid(row=1, column=3, padx=inner_padx)
        self._mode.grid(row=1, column=4, sticky="S", padx=(inner_padx * 4, inner_padx))
        self._select.grid(row=1, column=5, padx=(inner_padx, 0))

        # bottom ui
        self._output.grid(row=2, column=1, padx=(0, inner_padx))
        self._carry_out.grid(row=2, column=2, sticky="N", padx=(inner_padx, 120))

    def _create_image(self) -> None:
        self._img = PhotoImage(
            file=Path(__file__).resolve().parent.parent / "assets/background.png"
        )
        self._img_label = tk.Label(self, image=self._img, bd=0)
        self._img_label.place(x=0, y=0, relwidth=1, relheight=1)
        self._img_label.lower()

    @property
    def carry_in(self) -> bool:
        return self._carry_in.get_value()

    @property
    def a(self) -> int:
        return self._input_a.get_value()

    @property
    def b(self) -> int:
        return self._input_b.get_value()

    @property
    def mode(self) -> bool:
        return self._mode.get_value()

    @property
    def select(self) -> int:
        return self._select.get_value()

    def set_output(self, value: int) -> None:
        self._output.set_value(value)

    def set_carry_out(self, value: bool) -> None:
        self._carry_out.set_value(value)

    def add_input_callback(self, function: Callable):
        inputs = (
            self._carry_in,
            self._input_a,
            self._input_b,
            self._mode,
            self._select,
        )

        for widget in inputs:
            widget.add_callback(function)


if __name__ == "__main__":
    root = tk.Tk()
    gui = ALUWindow(root)
    gui.pack()
    root.mainloop()
