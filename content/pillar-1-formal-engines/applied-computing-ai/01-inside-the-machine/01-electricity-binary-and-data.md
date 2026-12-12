# Chapter 1.1: Electricity, Binary, and How Everything Becomes Data

**Estimated Read Time:** 12 minutes  
**Prerequisites:** None — just curiosity!  
**What You'll Unlock:**
- How billions of microscopic electrical switches represent numbers, text, photos, and music using only `0` and `1`.
- How to convert between everyday base-10 numbers, binary (base-2), and hexadecimal (base-16) in your head.
- Why an emoji, a Minecraft texture, and your favorite song are all stored as patterns of the exact same building blocks.

---

## The 30-Second Big Picture

Open your phone or laptop and look at the screen. You see colorful videos, emojis, video game worlds, and crisp text.

Yet inside the machine, there are no tiny paintings, no miniature speakers storing lyrics, and no tiny alphabet letters floating around. There is only **electricity** — specifically, tiny voltages switching **OFF** and **ON** billions of times per second.

Everything a computer ever stores, edits, or sends across the planet is translated into long strings of `0`s and `1`s. Once you learn that translation trick, the "magic" inside every device suddenly makes total sense.

---

## The Everyday Analogy: Light Switches in a Dark Stadium

Imagine you and your friend live across the street from each other at night, and you want to send secret messages using only a single bedroom light switch.

With **1 light switch**, you can only send **2 possible messages**:
- Light **OFF** (`0`) = "No"
- Light **ON** (`1`) = "Yes"

What if you install **3 light switches** in a row on your window? Now you have `2 × 2 × 2 = 8` different ON/OFF patterns (`000`, `001`, `010`, `011`, `100`, `101`, `110`, `111`). You could assign each pattern a number from `0` to `7`, or a different game to play after school!

Now imagine shrinking each switch so small that **billions** of them fit on a piece of silicon the size of your fingernail. That is literally what a modern computer chip is.

---

## Step-by-Step Deep Dive

### 1. Transistors: The Microscopic Light Switches

A **transistor** is a microscopic electronic switch with no moving parts that lets electricity flow (`ON = 1`) or blocks it (`OFF = 0`).

Why didn't engineers build computers with 10 voltage levels (`0` through `9`) instead of just `0` and `1`? Because real-world electricity is noisy — voltages wobble slightly from heat and interference.

Telling the difference between "low voltage" (`0`) and "high voltage" (`1`) is super reliable even at blazing speeds. Two states are rock-solid.

### 2. Bits, Bytes, and Sizing Up Data

A **bit** (short for *binary digit*) is a single `0` or `1` — the smallest possible unit of information in computing.

A **byte** is a neat bundle of **8 bits** grouped together (like `01001001`). Because each of the 8 switches has 2 choices, 1 byte can form `2^8 = 256` unique patterns — enough to represent numbers from `0` to `255`.

When you see file sizes on a phone or computer, you are just counting huge piles of bytes:

| Unit | Symbol | Approximate Size (Decimal) | Exact Binary Size (IEC) | Real-World Example |
| :--- | :--- | :--- | :--- | :--- |
| **Bit** | `b` | 1 single `0` or `1` | 1 bit | One yes/no flag |
| **Byte** | `B` | 8 bits | 8 bits | One plain English letter like `A` |
| **Kilobyte** | `KB` | 1,000 bytes | 1,024 bytes (`KiB`) | A short 1-page homework essay |
| **Megabyte** | `MB` | 1,000,000 bytes | 1,048,576 bytes (`MiB`) | A high-quality smartphone photo |
| **Gigabyte** | `GB` | 1,000,000,000 bytes | 1,073,741,824 bytes (`GiB`) | A 1-hour HD movie |
| **Terabyte** | `TB` | 1,000,000,000,000 bytes | ~1.099 trillion bytes (`TiB`) | A full gaming console SSD |

*(Notice the capitalization! Lowercase `b` = bits, uppercase `B` = bytes. Internet speeds are usually listed in **Mbps** = megabits per second, so divide by 8 to get megabytes per second!)*

### 3. Binary (Base-2) vs. Decimal (Base-10)

Humans naturally count in **decimal (base-10)** because we have 10 fingers. Each digit position is worth 10 times the one to its right: ones (`10^0`), tens (`10^1`), hundreds (`10^2`), thousands (`10^3`).

For example, `345` means: `(3 × 100) + (4 × 10) + (5 × 1)`.

Computers count in **binary (base-2)** because they only have 2 "fingers" (`0` and `1`). Each place value is **2 times** the one to its right: `1`, `2`, `4`, `8`, `16`, `32`, `64`, `128`.

#### Worked Example A: Binary to Decimal (`101101`₂ → ?₁₀)

Line up the bits underneath the powers of 2 from right to left, and add up every column that has a `1`:

| Place Value | `32` (`2^5`) | `16` (`2^4`) | `8` (`2^3`) | `4` (`2^2`) | `2` (`2^1`) | `1` (`2^0`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bit** | `1` | `0` | `1` | `1` | `0` | `1` |
| **Add?** | `+ 32` | `+ 0` | `+ 8` | `+ 4` | `+ 0` | `+ 1` |

Add them up: `32 + 8 + 4 + 1 = 45`. So `101101` in binary equals **45** in decimal!

#### Worked Example B: Decimal to Binary (`75`₁₀ → ?₂)

There are two easy ways. The **Repeated Division by 2** method works for any number: divide by 2, record the remainder (`0` or `1`), and read the remainders from **bottom to top**:

1. `75 ÷ 2 = 37` remainder **`1`**
2. `37 ÷ 2 = 18` remainder **`1`**
3. `18 ÷ 2 = 9` remainder **`0`**
4. `9 ÷ 2 = 4` remainder **`1`**
5. `4 ÷ 2 = 2` remainder **`0`**
6. `2 ÷ 2 = 1` remainder **`0`**
7. `1 ÷ 2 = 0` remainder **`1`**

Reading bottom-to-top gives **`1001011`**. Let's double-check: `64 + 8 + 2 + 1 = 75`. Spot on!

### 4. Hexadecimal: The Programmer's Shortcut

Reading a 32-bit binary string like `111111110101011100110011` makes human eyes cross. That is why engineers invented **hexadecimal (base-16)** — often just called **hex**.

Hex uses 16 symbols: `0`–`9` for values 0 to 9, and `A`–`F` for values 10 to 15 (`A=10, B=11, C=12, D=13, E=14, F=15`).

Why 16? Because **4 bits** can make `2^4 = 16` combinations (`0000` to `1111`). That means **every single hex digit maps cleanly to exactly 4 bits**, and **2 hex digits equal 1 full byte**!

Look at how a vivid coral-orange web color `#FF5733` shrinks from 24 ugly bits into 6 tidy hex characters:
- `FF` = `(15 × 16) + 15 = 255` (binary `1111 1111`) → Max Red!
- `57` = `(5 × 16) + 7 = 87` (binary `0101 0111`) → Medium-Low Green
- `33` = `(3 × 16) + 3 = 51` (binary `0011 0011`) → Low Blue

### 5. How Text, Pictures, and Sound Become Numbers

Once a computer can store numbers in binary, it can store *anything* — as long as everyone agrees on an **encoding** (a shared rulebook that translates real-world stuff into numbers and back).

```mermaid
flowchart LR
    E["Electricity (OFF / ON)"] --> B["Bits and Bytes (0s and 1s)"]
    B --> N["Numbers (Binary and Hex)"]
    N --> T["Text via ASCII and UTF-8"]
    N --> I["Images via RGB Pixels"]
    N --> A["Audio via Sound Wave Samples"]
```

#### Text: ASCII and UTF-8
**ASCII** (American Standard Code for Information Interchange) is a classic lookup table assigning numbers `0`–`127` to English letters, digits, and punctuation.

Look at how your name `"Ryan"` is stored in memory using ASCII:
- `'R'` → `82` → `01010010`
- `'y'` → `121` → `01111001`
- `'a'` → `97` → `01100001`
- `'n'` → `110` → `01101110`

ASCII only had room for 128 characters — great for English, terrible for Hindi, Japanese, Arabic, math symbols, and emojis! So the world created **Unicode** (a universal catalog of 150,000+ characters) and **UTF-8** (a clever variable-length encoding that uses 1 byte for standard English letters and 2–4 bytes for international scripts and emojis like `🚀`).

#### Images: RGB Pixels
Zoom way in on any photo and it dissolves into tiny colored squares called **pixels** (short for *picture elements*).

In standard **24-bit RGB color**, each pixel stores 3 bytes — one number from `0` to `255` each for **Red**, **Green**, and **Blue** light. Mixing them produces `256 × 256 × 256 = 16,777,216` possible colors!

Quick math check: a Full HD `1920 × 1080` screen has `2,073,600` pixels. Uncompressed, one single image frame takes `2,073,600 × 3 = 6,220,800` bytes (~6.2 MB)! (File formats like JPEG and PNG use smart **compression** — shrinking repeated patterns — so photos don't fill your storage immediately.)

#### Audio: Sampling Sound Waves
Sound in real life is a smooth wave of air pressure vibrating your eardrum. Computers can't store an infinite smooth curve, so a microphone performs **sampling** — measuring the wave's height thousands of times every second and saving each measurement as a number.

Standard CD-quality music samples **44,100 times per second** (`44.1 kHz`), storing each slice as a **16-bit number** (65,536 height levels) across 2 stereo channels (left and right ear). That works out to `44,100 × 2 bytes × 2 channels = 176,400` bytes per second — roughly 10.6 MB per minute before MP3 or AAC compression!

---

## Tiny Code / Hands-On Peek

You can ask Python to reveal the hidden binary and hexadecimal inside any word or color right now:

```python
# Peek inside how Python stores text and colors as numbers and bits!
name = "Ryan"

print("Letter | Decimal | Binary (8-bit) | Hex")
print("-" * 41)
for letter in name:
    code = ord(letter)  # ord() looks up the Unicode/ASCII number
    print(f"  {letter}    |   {code:3d}   |   {code:08b}     | 0x{code:02X}")

# Emojis use multiple bytes in UTF-8!
rocket_bytes = "🚀".encode("utf-8")
print("\nRocket emoji UTF-8 bytes:", list(rocket_bytes))
print("In hex:", rocket_bytes.hex(" ").upper())

# Coral-orange RGB color: #FF5733
red, green, blue = 0xFF, 0x57, 0x33
print(f"\nColor #FF5733 in decimal RGB: ({red}, {green}, {blue})")
```

**Try it live!**
- Run the interactive Python lab: [01_binary_and_logic_gates.py](../labs/01_binary_and_logic_gates.py) (see [labs/README.md](../labs/README.md) for setup).
- Flip live 8-bit light switches and watch Decimal, Hex, ASCII, and RGB colors update in real time inside the [Interactive Learning Portal](../portal/index.html)!

---

## "Wait, What About...?"

**Wait — how does the computer know if `01000001` means the number `65`, the letter `'A'`, or a dark shade of red?**  
Great catch! On its own, `01000001` is *just* eight bits — it has no label taped to it. The **program** reading that memory decides how to interpret it! A calculator reads it as `65`, a text editor reads it as `'A'`, and an image viewer reads it as part of a pixel's brightness. That is also why file extensions like `.txt`, `.png`, and `.mp3` exist — they tell software which rulebook to use.

**Wait — how do computers store negative numbers or decimals like `-12` or `3.14` if there are no minus signs or decimal points in binary?**  
Engineers invented clever binary encodings for those too! Negative integers use a system called **Two's Complement** (where the leftmost bit acts as a negative weight so addition works with the exact same hardware). Decimals like `3.14` use **Floating-Point** format (IEEE 754), which splits bits into a sign, a significant digits chunk, and an exponent — basically scientific notation (`3.14 × 10^0`) in base 2!

**Wait — why does a brand-new "500 GB" hard drive show up as ~465 GB on Windows?**  
Because of the `1000` vs. `1024` naming clash! Drive manufacturers measure in decimal gigabytes (`1,000^3` bytes), while Windows often measures in binary gibibytes (`1,024^3` bytes) while still labeling it "GB." Nothing is missing — `500,000,000,000 ÷ 1,024^3 ≈ 465.66`!

---

## Quick Cheat Sheet

| Concept | Plain-English Meaning | Example |
| :--- | :--- | :--- |
| **Transistor** | Microscopic electronic ON/OFF switch | Billions inside one CPU chip |
| **Bit / Byte** | 1 binary digit (`0`/`1`) / group of 8 bits | `01010010` = 1 byte |
| **Binary (Base-2)** | Number system using powers of 2 (`1, 2, 4, 8...`) | `101101`₂ = `45`₁₀ |
| **Hexadecimal (Base-16)** | Shorthand using `0-9` and `A-F` (1 digit = 4 bits) | `0xFF` = `11111111`₂ = `255`₁₀ |
| **ASCII / UTF-8** | Lookup rulebooks mapping numbers to text & emojis | `'R'` = `82`; `'🚀'` = 4 UTF-8 bytes |
| **RGB Pixel** | 3 numbers (0–255) for Red, Green, Blue light | `(255, 87, 51)` = `#FF5733` |
| **Audio Sampling** | Measuring a sound wave's height thousands of times/sec | 44,100 samples/sec (CD audio) |

---

## 3-Question Self-Check

**1. Convert the binary number `11010`₂ into a regular decimal (base-10) number.**
<details>
<summary>Show Answer</summary>

Line up the powers of 2 from right to left (`16, 8, 4, 2, 1`):  
`(1 × 16) + (1 × 8) + (0 × 4) + (1 × 2) + (0 × 1) = 16 + 8 + 2 = 26`.

</details>

**2. Why do programmers love hexadecimal (`0-9`, `A-F`) for viewing raw bytes and colors instead of regular decimal?**
<details>
<summary>Show Answer</summary>

Because `16 = 2^4`, every single hex digit maps cleanly to **exactly 4 binary bits**, and 2 hex digits equal exactly **1 byte (8 bits)**. Decimal (`10`) doesn't line up evenly with powers of 2, making bit patterns much harder to spot!

</details>

**3. Suppose a tiny retro game icon is `10 × 10` pixels in uncompressed 24-bit RGB color (3 bytes per pixel). How many bytes does it take?**
<details>
<summary>Show Answer</summary>

`10 × 10 = 100` pixels.  
`100 pixels × 3 bytes/pixel = 300 bytes` (which is `2,400` bits!).

</details>

---

[← Prev: 12-Month Builder Roadmap](../00-start-here/04-12-month-builder-roadmap.md) | [Home](../README.md) | [Next: Logic Gates and Boolean Magic →](./02-logic-gates-and-boolean-magic.md)
