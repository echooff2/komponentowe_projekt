from unittest import TestCase
from unittest import main as unittest_main

from nibble import NibbleValue

from alu import ALU


class TestLogicMode(TestCase):
    def test_op0000(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0000
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1100)

    def test_op0001(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0001
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1000)

    def test_op0010(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0010
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0100)

    def test_op0011(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0011
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), False)

    def test_op0100(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0100
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1110)

    def test_op0101(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0101
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1010)

    def test_op0110(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0110
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0110)

    def test_op0111(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b0111
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0010)

    def test_op1000(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1000
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1101)

    def test_op1001(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1001
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1001)

    def test_op1010(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1010
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0101)

    def test_op1011(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1011
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0001)

    def test_op1100(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1100
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), True)

    def test_op1101(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1101
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b1011)

    def test_op1110(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1110
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0111)

    def test_op1111(self):
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        opcode = 0b1111
        mode = True
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0011)


class TestArithmeticMode(TestCase):
    def test_op0000(self):
        opcode = 0b0000
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0011)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0000_carry(self):
        opcode = 0b0000
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 0b0011 + 1)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0001(self):
        opcode = 0b0001
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 7)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0001_carry(self):
        opcode = 0b0001
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 8)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0010(self):
        opcode = 0b0010
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 11)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0010_carry(self):
        opcode = 0b0010
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0001)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 0)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op0011(self):
        opcode = 0b0011
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 15)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0011_carry(self):
        opcode = 0b0011
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0001)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 0)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0100(self):
        opcode = 0b0100
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 5)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0100_carry(self):
        opcode = 0b0100
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 6)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0101(self):
        opcode = 0b0101
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 9)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0101_carry(self):
        opcode = 0b0101
        a = NibbleValue(0b0011)
        b = NibbleValue(0b0101)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 10)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op0110(self):
        opcode = 0b0110
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 1)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op0110_carry(self):
        opcode = 0b0110
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 2)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op0111(self):
        opcode = 0b0111
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0b0011)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op0111_carry(self):
        opcode = 0b0111
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 0b0100)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op1000(self):
        opcode = 0b1000
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 6)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op01000_carry(self):
        opcode = 0b1000
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 7)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1001(self):
        opcode = 0b1001
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 8)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op01001_carry(self):
        opcode = 0b1001
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 9)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1010(self):
        opcode = 0b1010
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 14)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op01010_carry(self):
        opcode = 0b1010
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 15)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1011(self):
        opcode = 0b1011
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 0)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op01011_carry(self):
        opcode = 0b1011
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 1)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op1100(self):
        opcode = 0b1100
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 10)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1100_carry(self):
        opcode = 0b1100
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 11)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1101(self):
        opcode = 0b1101
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 12)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1101_carry(self):
        opcode = 0b1101
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 13)
        self.assertEqual(output.get_carry_out(), 0)

    def test_op1110(self):
        opcode = 0b1110
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 2)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op1110_carry(self):
        opcode = 0b1110
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 3)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op1111(self):
        opcode = 0b1111
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        output = ALU(a, b, mode, opcode)
        self.assertEqual(output.get_value(), 4)
        self.assertEqual(output.get_carry_out(), 1)

    def test_op1111_carry(self):
        opcode = 0b1111
        a = NibbleValue(0b0101)
        b = NibbleValue(0b0011)
        mode = False
        carry = True
        output = ALU(a, b, mode, opcode, carry)
        self.assertEqual(output.get_value(), 5)
        self.assertEqual(output.get_carry_out(), 1)


if __name__ == "__main__":
    # a = NibbleValue(5)
    # b = NibbleValue(3)
    # out = (a - b).with_carry(1)
    # print(out)
    unittest_main()
