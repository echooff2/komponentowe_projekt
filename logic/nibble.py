from typing import Final, Self
from unittest import TestCase
from unittest import main as unittest_main


class NibbleArithmeticResult:
    __value: int

    def __init__(self, value: int):
        self.__value = value

    def with_carry(self, carry: int) -> "NibbleValue":
        assert carry in (0, 1)
        return NibbleValue(self.__value + carry)


class NibbleValue:
    MASK: Final[int] = 0b1111
    CARRY_BIT_POS: Final[int] = 4
    __inner: int

    def __init__(self, value: int):
        assert value <= 0b11111 and value >= 0
        self.__inner = value

    @classmethod
    def new_clipping(cls, value: int):
        return cls(value & cls.MASK)

    def get_value(self) -> int:
        return self.__inner & self.MASK

    def get_carry_out(self) -> int:
        return (self.__inner >> self.CARRY_BIT_POS) & 1

    def __add__(self, other: Self | int) -> NibbleArithmeticResult:
        if isinstance(other, type(self)):
            return NibbleArithmeticResult(self.__inner + other.__inner)
        elif isinstance(other, int):
            assert other >= 0 and other <= self.MASK
            return NibbleArithmeticResult(self.__inner + other)
        return NotImplemented

    __radd__ = __add__

    def __sub__(self, other: Self | int) -> NibbleArithmeticResult:
        if isinstance(other, type(self)):
            return NibbleArithmeticResult(self.__inner + ((~other.__inner) & self.MASK))
        elif isinstance(other, int):
            assert other >= 0 and other <= self.MASK
            return NibbleArithmeticResult(self.__inner + ((~other) & self.MASK))
        return NotImplemented

    def __rsub__(self, other: int) -> NibbleArithmeticResult:
        if isinstance(other, int):
            assert other >= 0 and other <= self.MASK
            return NibbleArithmeticResult(other + ((~self.__inner) & self.MASK))
        return NotImplemented

    def __invert__(self) -> Self:
        return type(self)((~self.__inner) & self.MASK)

    def __or__(self, other: Self) -> Self:
        # carry being ored is not a problem since logical operations are always done before
        # arithmetic on this alu
        return type(self)(self.__inner | other.__inner)

    def __and__(self, other: Self) -> Self:
        # carry being anded is not a problem since logical operations are always done before
        # arithmetic on this alu
        return type(self)(self.__inner & other.__inner)

    def __xor__(self, other: Self) -> Self:
        # carry being xored is not a problem since logical operations are always done before
        # arithmetic on this alu
        return type(self)(self.__inner ^ other.__inner)

    def __repr__(self) -> str:
        return f"NibbleValue {{ value: {self.get_value()}, carry: {self.get_carry_out()} }}"


class TestNibble(TestCase):
    def test_add(self):
        a = NibbleValue(15)
        b = NibbleValue(15)
        out = (a + b).with_carry(0)
        self.assertEqual(out.get_value(), 14)
        self.assertEqual(out.get_carry_out(), 1)

        a = NibbleValue(0)
        b = NibbleValue(0)
        out = (a + b).with_carry(0)
        self.assertEqual(out.get_value(), 0)
        self.assertEqual(out.get_carry_out(), 0)

    def test_sub(self):
        a = NibbleValue(8)
        b = NibbleValue(4)
        out = (a - b).with_carry(1)
        self.assertEqual(out.get_value(), 4)
        self.assertEqual(out.get_carry_out(), 1)

        a = NibbleValue(0)
        b = NibbleValue(15)
        out = (a - b).with_carry(1)
        self.assertEqual(out.get_value(), 1)
        self.assertEqual(out.get_carry_out(), 0)

        a = NibbleValue(8)
        b = NibbleValue(9)
        out = (a - b).with_carry(1)
        self.assertEqual(out.get_value(), 0b1111)
        self.assertEqual(out.get_carry_out(), 0)

    def test_ab_minus_1(self):
        a = NibbleValue(0b0110)
        b = NibbleValue(0b1010)
        out = ((a & b) - 1).with_carry(1)
        self.assertEqual(out.get_value(), 1)
        self.assertEqual(out.get_carry_out(), 1)

    def test_rsub(self):
        a = NibbleValue(0b1000)
        b = 0b0010
        # 0b0010 - 0b1000
        # ~0b1000 = 0b0111
        # 0b0010 + 0b0111 = 0b1001
        # 0b1001 + 1 = 0b1010
        # check: 2 - 8 = -6; 0b1010 = -8 + 2 = -6
        out = (b - a).with_carry(1)
        self.assertEqual(out.get_value(), 0b1010)
        self.assertEqual(out.get_carry_out(), 0)

    def test_radd(self):
        a = NibbleValue(0b1000)
        b = 2
        out1 = (a + b).with_carry(0)
        out2 = (b + a).with_carry(0)
        self.assertEqual(out1.get_value(), out2.get_value())
        self.assertEqual(out1.get_carry_out(), out2.get_carry_out())

    def test_rsub_order(self):
        out = (2 - NibbleValue(8)).with_carry(1)
        self.assertEqual(out.get_value(), 0b1010)
        self.assertEqual(out.get_carry_out(), 0)

    def test_chained_add_overflow_assertion(self):
        a = NibbleValue(15)
        b = NibbleValue(15)
        out = (a + b).with_carry(1)
        self.assertEqual(out.get_value(), 0b1111)
        self.assertEqual(out.get_carry_out(), 1)

    def test_chained_add_leaks_carry(self):
        # 0b1000 + 0b1000 + 0b0001
        # 0b10000 + 0b0001 = 0b10001
        out = (NibbleValue(8) + NibbleValue(8)).with_carry(1)
        self.assertEqual(out.get_value(), 1)
        self.assertEqual(out.get_carry_out(), 1)

    def test_edge_a_minus_b_minus_1(self):
        a = NibbleValue(15)
        b = NibbleValue(0)
        out = (a - b).with_carry(0)
        # 0b1111 - 0b0000
        # 0b1111 + 0b1111 = 0b11110 (carry=1, val=0b1110=14)
        # 0b11110 + 1 = 0b11111
        # 0b11111 - 0b0001
        # 0b11111 + 0b1110 + 1
        # overflow
        # which is why (a - b) actually evals into (a - b - 1) and with_carry(1) to get (a - b)

        # on circuit since the + 1 never happens expected should be
        # val=14, carry=1
        self.assertEqual(out.get_value(), 14)
        self.assertEqual(out.get_carry_out(), 1)

    def test_negative_init_raises(self):
        with self.assertRaises(AssertionError):
            NibbleValue(-1)

    def test_unsupported_operand_type(self):
        with self.assertRaisesRegex(TypeError, "unsupported operand type"):
            _ = NibbleValue(1) + 1.5  # type: ignore[operator]

        with self.assertRaisesRegex(TypeError, "unsupported operand type"):
            _ = NibbleValue(1) - "1"  # type: ignore[operator]

    def test_negative(self):
        a = NibbleValue(0b1100)
        out = ~a
        self.assertEqual(out.get_value(), 0b0011)
        self.assertEqual(out.get_carry_out(), 0)


if __name__ == "__main__":
    unittest_main()
