from .nibble import NibbleValue
from .alu import ALU
from ui.window import ALUWindow


class ALUController:
    def __init__(self, gui: ALUWindow):
        self.gui = gui
        self.gui.add_input_callback(self.update)
        self.update()

    def update(self, *_) -> None:
        result = ALU(
            a=NibbleValue(self.gui.a),
            b=NibbleValue(self.gui.b),
            logic_mode=self.gui.mode,
            select=self.gui.select,
            carry_in=self.gui.carry_in,
        )

        self.gui.set_output(result.get_value())
        self.gui.set_carry_out(result.get_carry_out())
