"""
Lab 01: Binary, Logic Gates, and a 4-Bit Adder Built Purely From NAND!
======================================================================
Welcome, Ryan!

Every computer on Earth -- from your phone to massive AI supercomputers --
is built from billions of tiny switches that only know two states:
  0 (OFF / low voltage) and 1 (ON / high voltage).

In this lab, you will prove something mind-blowing:
  1. Text is secretly just numbers (ASCII), and numbers are just binary (0s & 1s).
  2. From ONE single building block -- the NAND gate -- you can build EVERY
     other logic gate (NOT, AND, OR, XOR).
  3. By wiring those gates together, you can build a real working 4-bit
     binary calculator (a Ripple-Carry Adder) without ever using Python's `+`
     operator for the addition itself!

Run me with:
    python labs/01_binary_and_logic_gates.py
"""


# ---------------------------------------------------------------------------
# PART 1: Text -> ASCII Numbers -> 8-Bit Binary (and back!)
# ---------------------------------------------------------------------------

def char_to_8bit_binary(ch: str) -> str:
    """Convert a single ASCII character into an 8-bit binary string (1 byte)."""
    code = ord(ch)  # ord('A') == 65
    # Build the 8 bits manually from 128 down to 1 so you can see the math!
    bits = []
    remaining = code
    for place_value in (128, 64, 32, 16, 8, 4, 2, 1):
        if remaining >= place_value:
            bits.append("1")
            remaining -= place_value
        else:
            bits.append("0")
    return "".join(bits)


def binary_8bit_to_char(bits: str) -> str:
    """Convert an 8-bit binary string back into its ASCII character."""
    total = 0
    for bit, place_value in zip(bits, (128, 64, 32, 16, 8, 4, 2, 1)):
        if bit == "1":
            total += place_value
    return chr(total)


def demo_text_to_binary() -> None:
    print("=" * 68)
    print("PART 1: HOW COMPUTERS STORE TEXT AS 0s AND 1s (ASCII -> BINARY)")
    print("=" * 68)

    message = "RYAN!"
    print(f"Secret word to encode: '{message}'\n")
    print(f"{'Char':<6} | {'ASCII (Dec)':<11} | {'8-Bit Binary':<14} | Place Values Added")
    print("-" * 68)

    encoded_bytes = []
    for ch in message:
        code = ord(ch)
        bits = char_to_8bit_binary(ch)
        encoded_bytes.append(bits)
        # Show which powers of two were switched ON
        active_places = [
            str(pv) for bit, pv in zip(bits, (128, 64, 32, 16, 8, 4, 2, 1)) if bit == "1"
        ]
        breakdown = " + ".join(active_places) + f" = {code}"
        print(f"  '{ch}'  | {code:<11} | {bits:<14} | {breakdown}")

    # Decode back to verify we didn't lose a single bit!
    decoded = "".join(binary_8bit_to_char(b) for b in encoded_bytes)
    assert decoded == message, f"Round-trip failed: {decoded} != {message}"
    print("-" * 68)
    print(f"Full binary wire signal : {' '.join(encoded_bytes)}")
    print(f"Decoded back from bits  : '{decoded}'  [PASS]\n")


# ---------------------------------------------------------------------------
# PART 2: The Universal NAND Gate -> All Other Logic Gates
# ---------------------------------------------------------------------------

def nand_gate(a: int, b: int) -> int:
    """
    The ONLY primitive gate in our entire virtual computer!
    NAND ("NOT AND") outputs 0 ONLY when BOTH inputs are 1. Otherwise 1.
    """
    return 0 if (a == 1 and b == 1) else 1


def not_gate(a: int) -> int:
    """Flip a bit (0 -> 1, 1 -> 0) by wiring the same signal to both NAND inputs."""
    return nand_gate(a, a)


def and_gate(a: int, b: int) -> int:
    """AND = NOT(NAND(a, b)). Outputs 1 only when BOTH inputs are 1."""
    return not_gate(nand_gate(a, b))


def or_gate(a: int, b: int) -> int:
    """OR = NAND(NOT(a), NOT(b)) (De Morgan's Law!). Outputs 1 if EITHER input is 1."""
    return nand_gate(not_gate(a), not_gate(b))


def xor_gate(a: int, b: int) -> int:
    """
    XOR ("Exclusive OR"): Outputs 1 when the two inputs are DIFFERENT.
    Built from 4 NAND gates -- the heart of binary addition!
    """
    u = nand_gate(a, b)
    v = nand_gate(a, u)
    w = nand_gate(b, u)
    return nand_gate(v, w)


def demo_logic_gates() -> None:
    print("=" * 68)
    print("PART 2: BUILDING EVERY LOGIC GATE PURELY FROM NAND")
    print("=" * 68)
    print("Notice: NOT, AND, OR, and XOR below ONLY call nand_gate()!\n")
    print("  A | B || NOT A | AND | OR | XOR | NAND")
    print("  --+---++-------+-----+----+-----+-----")

    expected = {
        (0, 0): (1, 0, 0, 0, 1),
        (0, 1): (1, 0, 1, 1, 1),
        (1, 0): (0, 0, 1, 1, 1),
        (1, 1): (0, 1, 1, 0, 0),
    }

    for (a, b), (exp_not, exp_and, exp_or, exp_xor, exp_nand) in expected.items():
        got = (not_gate(a), and_gate(a, b), or_gate(a, b), xor_gate(a, b), nand_gate(a, b))
        assert got == (exp_not, exp_and, exp_or, exp_xor, exp_nand), f"Gate mismatch for {(a, b)}"
        print(f"  {a} | {b} ||   {got[0]}   |  {got[1]}  |  {got[2]} |  {got[3]}  |  {got[4]}")

    print("\nAll 5 logic gate truth tables verified! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 3: Half Adder -> Full Adder -> 4-Bit Ripple-Carry Adder
# ---------------------------------------------------------------------------

def half_adder(a: int, b: int) -> tuple[int, int]:
    """
    Adds two 1-bit numbers (a and b).
    Returns (sum_bit, carry_out):
      0 + 0 = sum 0, carry 0
      0 + 1 = sum 1, carry 0
      1 + 0 = sum 1, carry 0
      1 + 1 = sum 0, carry 1  (which is '10' in binary = 2!)
    """
    sum_bit = xor_gate(a, b)
    carry_out = and_gate(a, b)
    return sum_bit, carry_out


def full_adder(a: int, b: int, carry_in: int) -> tuple[int, int]:
    """
    Adds two 1-bit numbers PLUS a carry bit coming from the column to the right.
    Built by chaining two Half Adders and one OR gate!
    """
    sum1, carry1 = half_adder(a, b)
    final_sum, carry2 = half_adder(sum1, carry_in)
    carry_out = or_gate(carry1, carry2)
    return final_sum, carry_out


def int_to_4bits_lsb(n: int) -> list[int]:
    """Convert an integer (0..15) to 4 bits ordered [bit0 (1s), bit1 (2s), bit2 (4s), bit3 (8s)]."""
    return [(n >> i) & 1 for i in range(4)]


def bits_lsb_to_int(bits_lsb: list[int]) -> int:
    """Convert a list of bits [bit0, bit1, ...] back into a decimal integer."""
    value = 0
    for i, bit in enumerate(bits_lsb):
        value += bit * (2 ** i)
    return value


def add_4bit_with_gates(a_num: int, b_num: int) -> tuple[int, str]:
    """
    Add two 4-bit numbers (0..15) using ONLY four chained Full Adders!
    The carry ripples from bit 0 -> bit 1 -> bit 2 -> bit 3 -> overflow bit 4.
    Returns (decimal_sum, 5bit_binary_string).
    """
    a_bits = int_to_4bits_lsb(a_num)
    b_bits = int_to_4bits_lsb(b_num)

    result_bits_lsb = []
    carry = 0  # No incoming carry on the rightmost column

    for bit_index in range(4):
        sum_bit, carry = full_adder(a_bits[bit_index], b_bits[bit_index], carry)
        result_bits_lsb.append(sum_bit)

    # The final carry becomes the 5th bit (the 16s place!)
    result_bits_lsb.append(carry)

    decimal_sum = bits_lsb_to_int(result_bits_lsb)
    # Reverse to print human-readable MSB -> LSB (16s, 8s, 4s, 2s, 1s)
    binary_str = "".join(str(b) for b in reversed(result_bits_lsb))
    return decimal_sum, binary_str


def demo_4bit_adder() -> None:
    print("=" * 68)
    print("PART 3: 4-BIT BINARY RIPPLE-CARRY ADDER (PURE LOGIC GATES!)")
    print("=" * 68)

    sample_cases = [
        (0, 0),
        (3, 5),
        (7, 4),
        (9, 7),    # Triggers the 5th carry/overflow bit (16)!
        (12, 11),
        (15, 15),  # Maximum 4-bit + 4-bit sum = 30
    ]

    print(f"{'A (Dec / Bin)':<15} + {'B (Dec / Bin)':<15} = {'Gate Sum (Bin / Dec)':<22} | Check")
    print("-" * 68)
    for a, b in sample_cases:
        gate_sum, gate_bin = add_4bit_with_gates(a, b)
        assert gate_sum == a + b
        a_str = f"{a:2d} ({a:04b})"
        b_str = f"{b:2d} ({b:04b})"
        res_str = f"{gate_bin} ({gate_sum:2d})"
        print(f"{a_str:<15} + {b_str:<15} = {res_str:<22} | [OK]")

    # Exhaustive verification: test EVERY SINGLE PAIR from 0+0 to 15+15!
    total_tested = 0
    for a in range(16):
        for b in range(16):
            gate_sum, _ = add_4bit_with_gates(a, b)
            assert gate_sum == a + b, f"Adder bug: {a} + {b} gave {gate_sum}"
            total_tested += 1

    print("-" * 68)
    print(f"Exhaustive Hardware Test: {total_tested}/256 possible 4-bit sums PASSED! [PASS]")
    print("\nTRY TWEAKING THIS:")
    print("  1. Change `message = 'RYAN!'` in demo_text_to_binary() to your own phrase.")
    print("  2. Extend add_4bit_with_gates() to an 8-bit adder (loop range(8) for 0..255)!")


if __name__ == "__main__":
    demo_text_to_binary()
    demo_logic_gates()
    demo_4bit_adder()
