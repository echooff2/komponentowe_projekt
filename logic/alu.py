from .nibble import NibbleValue


def ALU(
    a: NibbleValue,
    b: NibbleValue,
    logic_mode: bool,
    select: int,
    carry_in: bool = False,
):
    if logic_mode:
        match select:
            case 0b0000:
                return ~a
            case 0b0001:
                return ~(a | b)
            case 0b0010:
                return ~a & b
            case 0b0011:
                return NibbleValue(0)
            case 0b0100:
                return ~(a & b)
            case 0b0101:
                return ~b
            case 0b0110:
                return a ^ b
            case 0b0111:
                return a & ~b
            case 0b1000:
                return ~a | b
            case 0b1001:
                return ~(a ^ b)
            case 0b1010:
                return b
            case 0b1011:
                return a & b
            case 0b1100:
                return NibbleValue(1)
            case 0b1101:
                return a | ~b
            case 0b1110:
                return a | b
            case 0b1111:
                return a
    else:
        match select:
            case 0b0000:
                return (a + 0).with_carry(carry_in)
            case 0b0001:
                return ((a | b) + 0).with_carry(carry_in)
            case 0b0010:
                return ((a | ~b) + 0).with_carry(carry_in)
            case 0b0011:
                return NibbleValue(0) if carry_in else NibbleValue(15)
            case 0b0100:
                return (a + (a & ~b)).with_carry(carry_in)
            case 0b0101:
                return ((a | b) + (a & ~b)).with_carry(carry_in)
            case 0b0110:
                return (a - b).with_carry(carry_in)
            case 0b0111:
                return ((a & ~b) - 0).with_carry(carry_in)
            case 0b1000:
                return (a + (a & b)).with_carry(carry_in)
            case 0b1001:
                return (a + b).with_carry(carry_in)
            case 0b1010:
                return ((a & b) + (a | ~b)).with_carry(carry_in)
            case 0b1011:
                return ((a & b) - 0).with_carry(carry_in)
            case 0b1100:
                return (a + a).with_carry(carry_in)
            case 0b1101:
                return ((a | b) + a).with_carry(carry_in)
            case 0b1110:
                return ((a | ~b) + a).with_carry(carry_in)
            case 0b1111:
                return (a - 0).with_carry(carry_in)
