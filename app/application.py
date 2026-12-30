import ctypes
import tkinter as tk
from ui.window import ALUWindow
from logic.controller import ALUController


class Application:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("ALU Simulator 74181")
        self.root.iconbitmap("assets/favicon.ico")
        self.root.resizable(False, False)

        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
                "xd"
            )  # enables taskbar icon on windows
        except AttributeError:
            pass

        self.window = ALUWindow(self.root, padx=20, pady=20)
        self.window.pack()
        self.controller = ALUController(self.window)

    def run(self) -> None:
        self.root.mainloop()
