# Chapter 02: Logic Gates and Circuits — Thinking with Switches

> **Big Idea in One Sentence:** By wiring simple true-or-false switches called logic gates together — in fact, using just ONE universal gate called NAND — you can build adders, selectors, memory cells, and an entire computer processor from scratch.

> **Reading Time:** ~14 min | **Prerequisites:** Chapter 01 (Binary numbers) | **Interactive Lab:** Logic Gates & Full Adder

## The Everyday Hook

Imagine you and your friends build a high-tech treehouse with a secret electronic door lock. You decide on a rock-solid security rule:

> "The door unlocks if you have the **Keycard** AND type the **Secret PIN**, OR if the **Emergency Override** button is pressed — EXCEPT never when **Lockdown Mode** is turned on!"

Look closely at that sentence. It has no fractions, no decimals, no fancy calculus — just four yes-or-no signals (`Keycard`, `PIN`, `Override`, `Lockdown`) combined with the words **AND**, **OR**, and **NOT**.

In 1854, an English mathematician named **George Boole** realized that everyday logical statements follow clean, predictable rules of algebra — now called **Boolean Logic**. Eighty-three years later, a 21-year-old graduate student named **Claude Shannon** (yes, the same Claude Shannon who will invent Information Theory in Chapter 03!) wrote what is often called the most famous master's thesis in history. He proved that Boole's true/false rules map *one-to-one* onto electrical switches wired in series and parallel!

That single insight bridged pure logic and physical hardware. Every video game, calculator, and supercomputer on Earth is simply billions of tiny Boolean switches working together in harmony.

---

## Boolean Logic and Truth Tables: The Rules of `0` and `1`

In Boolean logic, there are only two values: `0` (**False / OFF**) and `1` (**True / ON**). A **logic gate** is a tiny electronic circuit that takes one or more input bits and outputs a single bit according to a fixed rule.

To see everything a gate can ever do, we write a **truth table** — a complete cheat sheet listing every possible combination of inputs and the resulting output.

Meet the four essential gates:

1. **NOT (Inverter):** Flips the bit! `0` becomes `1`, and `1` becomes `0`.
2. **AND:** Outputs `1` *only* when **both** inputs are `1`. (Like two switches in a row on one wire — both must close for electricity to flow!)
3. **OR:** Outputs `1` when **at least one** input is `1` (including when both are `1`!).
4. **XOR (Exclusive OR):** Outputs `1` when the inputs are **different** — one or the other, *never both*!

Here are their truth tables side by side:

| Input `A` | Input `B` | `NOT A` | `A AND B` | `A OR B` | `A XOR B` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `1` | `0` | `0` | `0` |
| `0` | `1` | `1` | `0` | `1` | `1` |
| `1` | `0` | `0` | `0` | `1` | `1` |
| `1` | `1` | `0` | `1` | `1` | `0` |

Engineers also draw crisp shapes for these gates so circuit blueprints are easy to read at a glance:

```text
   NOT                 AND                  OR                   XOR
  A --|>o-- Y       A --|   \           A --\   \            A --)\   \
                        |AND )-- Y           )OR )-- Y            ))XOR)-- Y
                    B --|___/           B --/___/            B --)/___/
```

Notice the tiny circle (`o`) on the tip of the **NOT** gate — in circuit diagrams, that little bubble always means "flip the bit!"

<details><summary>Go Deeper: The Real Math Behind It</summary>

In formal Boolean algebra, we write `NOT A` as $\neg A$, `A AND B` as $A \land B$, `A OR B` as $A \lor B$, and `A XOR B` as $A \oplus B$.

Boolean algebra obeys elegant laws just like regular arithmetic — plus two famous superpowers called **De Morgan's Laws**:

$$\neg(A \land B) = (\neg A) \lor (\neg B)$$

$$\neg(A \lor B) = (\neg A) \land (\neg B)$$

Translate the first law into plain English: saying *"It is NOT true that it is both sunny AND warm"* means the exact same thing as *"Either it is NOT sunny, OR it is NOT warm."*

Verify the first law on all four input pairs:
- $A=0, B=0$: $\neg(0 \land 0) = \neg 0 = 1$, and $(\neg 0) \lor (\neg 0) = 1 \lor 1 = 1$. Match!
- $A=0, B=1$: $\neg(0 \land 1) = \neg 0 = 1$, and $(\neg 0) \lor (\neg 1) = 1 \lor 0 = 1$. Match!
- $A=1, B=0$: $\neg(1 \land 0) = \neg 0 = 1$, and $(\neg 1) \lor (\neg 0) = 0 \lor 1 = 1$. Match!
- $A=1, B=1$: $\neg(1 \land 1) = \neg 1 = 0$, and $(\neg 1) \lor (\neg 1) = 0 \lor 0 = 0$. Match!

De Morgan's Laws let chip designers rewrite clumsy circuits into sleek, faster equivalents — and they unlock the secret of universal gates next!

</details>

---

## NAND: The Ultimate Lego Brick of Computing

Suppose a factory wants to manufacture computer chips as cheaply as possible. Does it need to stock four different kinds of gates (`NOT`, `AND`, `OR`, `XOR`)?

Amazingly, **NO!** You can build an *entire modern CPU* using **just ONE single type of gate**: **NAND**!

**NAND** stands for **NOT-AND**. Simply run an `AND` gate and flip its output with a `NOT` bubble. So `A NAND B` outputs `0` *only* when both `A` and `B` are `1`; in the other three rows, it outputs `1`:

| `A` | `B` | `A AND B` | `A NAND B` |
| :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `1` |
| `0` | `1` | `0` | `1` |
| `1` | `0` | `0` | `1` |
| `1` | `1` | `1` | `0` |

Why is **NAND** called a **universal gate**? Because you can construct `NOT`, `AND`, and `OR` purely by wiring `NAND` gates together! Let's prove it right now:

### 1. Building `NOT` from 1 NAND Gate
Split wire `A` into *both* inputs of a single NAND gate: `NAND(A, A)`.
- If `A = 0`: `NAND(0, 0) = 1`.
- If `A = 1`: `NAND(1, 1) = 0`.
Boom! That is a perfect `NOT` gate!

### 2. Building `AND` from 2 NAND Gates
Since `NAND` is just a flipped `AND`, flipping it *again* cancels out the flip! Take `NAND(A, B)` and feed its result into our NAND-built `NOT` gate:

$$\text{AND}(A, B) = \text{NAND}(\text{NAND}(A, B), \text{NAND}(A, B))$$

### 3. Building `OR` from 3 NAND Gates
Use De Morgan's magic: invert `A` first, invert `B` first, and feed both inverted wires into a final `NAND` gate!

$$\text{OR}(A, B) = \text{NAND}(\text{NOT}(A), \text{NOT}(B)) = \text{NAND}(\text{NAND}(A, A), \text{NAND}(B, B))$$

Let's sanity-check that `OR` trick when `A = 0, B = 0`: `NOT(0) = 1` and `NOT(0) = 1`, and `NAND(1, 1) = 0`. Try `A = 1, B = 0`: `NOT(1) = 0` and `NOT(0) = 1`, and `NAND(0, 1) = 1`! It matches `OR` on every single row!

```text
  NOT from NAND:       A --+--|    \
                           |  |NAND )o-- NOT A
                           +--|____/

  OR from 3 NANDs:     A --[NOT(NAND)]--\
                                         |NAND )o-- A OR B
                       B --[NOT(NAND)]--/
```

Once you have `NOT`, `AND`, and `OR`, you can build `XOR` (just 4 NAND gates!), adders, multipliers, memory, and an entire computer! (Fun fact: **NOR** — "NOT-OR" — is also a universal gate, and NASA actually built the **Apollo Guidance Computer** that landed humans on the Moon almost entirely out of `NOR` gates!)

<details><summary>Go Deeper: The Real Math Behind It</summary>

Why are `NOT`, `AND`, and `OR` enough to build *every* possible Boolean function $f: \{0, 1\}^n \to \{0, 1\}$?

Pick any truth table with $n$ input bits. Look at every row where the desired output is `1`. For each such row, write one `AND` clause (using $x_i$ if that row has a `1` and $\neg x_i$ if that row has a `0`) that turns ON exclusively for that row. Then combine all those clauses with `OR`!

For example, for `XOR`, the output is `1` in rows `(0, 1)` and `(1, 0)`, giving the exact **Disjunctive Normal Form** (sum-of-products):

$$A \oplus B = (\neg A \land B) \lor (A \land \neg B)$$

Because ANY truth table can be written with `AND`, `OR`, and `NOT`, and because `NAND` alone can build all three, `NAND` is **functionally complete** — it can realize every single one of the $2^{2^n}$ possible $n$-input Boolean functions! (Check $n = 2$: there are $2^{2^2} = 2^4 = 16$ distinct two-input logic gates in total.)

</details>

---

## Teaching Switches to Do Math: Adders and Multiplexers

Now for the jaw-dropping moment: how do pure true/false gates actually perform **arithmetic**?

### Step 1: The Half Adder (Adding Two 1-Bit Numbers)

Write out all four ways to add two single bits, `A` and `B`, in binary:

| `A` | `B` | Binary Total | **Carry** (`2`s place) | **Sum** (`1`s place) |
| :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `00` (0) | `0` | `0` |
| `0` | `1` | `01` (1) | `0` | `1` |
| `1` | `0` | `01` (1) | `0` | `1` |
| `1` | `1` | `10` (2) | `1` | `0` |

Wait a second — squint at the last two columns!
- The **Sum** column is `0, 1, 1, 0` — that is literally **`A XOR B`**!
- The **Carry** column is `0, 0, 0, 1` — that is literally **`A AND B`**!

Just **two gates** (`XOR` and `AND`) already know how to add! Engineers call this tiny circuit a **Half Adder**.

### Step 2: The Full Adder (Handling the Carry-In!)

Why is it only a *half* adder? Remember adding multi-digit numbers by hand: when you add the tens column, you have to add *three* digits — the top digit, the bottom digit, AND any **Carry-In ($C_{in}$)** spilling over from the right!

A **Full Adder** takes three input bits (`A`, `B`, and $C_{in}$) and outputs two bits: **Sum** and **Carry-Out ($C_{out}$)**. Here is its complete 8-row truth table:

| `A` | `B` | $C_{in}$ | Total ($A + B + C_{in}$) | **Sum** | $C_{out}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | 0 (`00`) | `0` | `0` |
| `0` | `0` | `1` | 1 (`01`) | `1` | `0` |
| `0` | `1` | `0` | 1 (`01`) | `1` | `0` |
| `0` | `1` | `1` | 2 (`10`) | `0` | `1` |
| `1` | `0` | `0` | 1 (`01`) | `1` | `0` |
| `1` | `0` | `1` | 2 (`10`) | `0` | `1` |
| `1` | `1` | `0` | 2 (`10`) | `0` | `1` |
| `1` | `1` | `1` | 3 (`11`) | `1` | `1` |

You can build a Full Adder by snapping together **two Half Adders and one OR gate**:

```text
  STAGE 1 (Half Adder 1)          STAGE 2 (Half Adder 2)         FINAL CARRY

  A ---> [ XOR ] ---> S1          S1 ---> [ XOR ] -----------------> Sum
  B ---> [     ]                C_in ---> [     ]

                                  S1 ---> [ AND ] ---> C2 --\
                                C_in ---> [     ]            +---> [ OR ] ---> C_out
                                                             |
  A ---> [ AND ] ---> C1 -----------------------------------/
  B ---> [     ]
```

In Boolean symbols:

$$\text{Sum} = A \oplus B \oplus C_{in}$$

$$C_{out} = (A \land B) \lor (C_{in} \land (A \oplus B))$$

Plain English: `Sum` is `1` whenever an odd number of inputs are `1`, and `C_out` is `1` whenever at least *two* of the three inputs are `1`!

### Step 3: The 4-Bit Ripple-Carry Adder

Now chain **four Full Adders** side by side so the Carry-Out of each column feeds into the Carry-In of the column to its left — just like long addition on paper!

```text
        A3 B3           A2 B2           A1 B1           A0 B0
         |  |            |  |            |  |            |  |
       +------+   C3   +------+   C2   +------+   C1   +------+
C4 <---| FA 3 |<-------| FA 2 |<-------| FA 1 |<-------| FA 0 |<--- C0 = 0
       +------+        +------+        +------+        +------+
          |               |               |               |
          v               v               v               v
         S3              S2              S1              S0
```

Let's trace adding **`0101` (5)** + **`0011` (3)** right to left!
- **Column 0 (1s place):** $A_0=1, B_0=1, C_0=0 \to 1+1+0 = 2 \implies S_0 = \mathbf{0}, C_1 = 1$.
- **Column 1 (2s place):** $A_1=0, B_1=1, C_1=1 \to 0+1+1 = 2 \implies S_1 = \mathbf{0}, C_2 = 1$.
- **Column 2 (4s place):** $A_2=1, B_2=0, C_2=1 \to 1+0+1 = 2 \implies S_2 = \mathbf{0}, C_3 = 1$.
- **Column 3 (8s place):** $A_3=0, B_3=0, C_3=1 \to 0+0+1 = 1 \implies S_3 = \mathbf{1}, C_4 = 0$.

Read the result `(S3 S2 S1 S0)` = **`1000`**, which is **$8$** in decimal! Five plus three equals eight — computed purely by mindless ON/OFF switches!

### Step 4: The Multiplexer (MUX) — The Traffic Cop of a CPU

Besides adding numbers, a computer constantly needs to *choose* between different data wires (for instance: "Send the Adder's answer to the screen, OR send the Multiplier's answer?").

A **2-to-1 Multiplexer (MUX)** is a digital railroad switch. It takes two data wires ($D_0$ and $D_1$) plus one **Selector bit ($S$)**:
- If $S = 0$, the output $Y$ copies $D_0$.
- If $S = 1$, the output $Y$ copies $D_1$.

```text
  D0 -----\
           |  2-to-1  |
           |   MUX    |-----> Y  (D0 if S=0, D1 if S=1)
  D1 -----/     ^
                |
                S (Selector)
```

Its Boolean formula is super neat:

$$Y = (\neg S \land D_0) \lor (S \land D_1)$$

Check both cases! When $S = 0$, $\neg S = 1$, so the first term passes $D_0$ through while the second term turns off (`0`). When $S = 1$, the first term turns off and the second term passes $D_1$ through!

---

## How Do Circuits Remember? Latches and Flip-Flops

Look back at every circuit we just built — the Half Adder, Full Adder, Ripple-Carry Adder, and Multiplexer. They all share a major limitation: they are **combinational circuits**. Their outputs depend *only* on the voltages entering them **right this instant**. The microsecond you unplug the inputs, the answer vanishes. They have **zero memory**!

So how on Earth does your computer remember your high score, store RAM, or keep track of what step a program is on?

The trick is deceptively simple — and mind-bending: **loop a gate's output back around into its own input!** Circuits with feedback loops are called **sequential logic**, because their output depends on both current inputs *and* past history.

Meet the **SR Latch** (**S**et-**R**eset Latch), built from two cross-coupled **NOR** gates (remember: `NOR` outputs `1` *only* when both inputs are `0`!):

```text
  R (Reset) -------------->\
                            ) NOR )o------+-------> Q  (Stored Bit!)
            +------------->/____/         |
            |                             |
            `----\               .--------+  (Q loops down to bottom NOR)
                  \             /
                   \           /
                    \         /
                     \       /
                      \     /
                       \   /
                        \ /   (wires cross WITHOUT touching!)
                        / \
                       /   \
                      /     \
                     /       \
                    /         \
            .------'           \----------+  (Q_not loops up to top NOR)
            |                             |
            +------------->\____\         |
                            ) NOR )o------+-------> Q_not  (Opposite of Q)
  S (Set) ---------------->/
```

Watch what happens when you tap the buttons like a light switch with memory:

1. **Tap SET (`S = 1, R = 0`):** Because `S = 1`, the bottom NOR gate immediately forces `Q_not = 0`. That `0` loops up to the top NOR gate along with `R = 0`. Both top inputs are `0`, so the top NOR gate outputs **`Q = 1`**!
2. **Let go of both buttons (`S = 0, R = 0` — HOLD!):** Now watch the magic! Even though `S` dropped back to `0`, the top output `Q = 1` is *still looping down* into the bottom NOR gate, keeping `Q_not = 0`, which keeps looping up to hold **`Q = 1`**! The circuit **remembers `1`** forever (as long as power stays on)!
3. **Tap RESET (`S = 0, R = 1`):** Now `R = 1` forces the top NOR gate to **`Q = 0`**. That `0` loops down with `S = 0` to turn `Q_not = 1`.
4. **Let go again (`S = 0, R = 0` — HOLD!):** Now `Q_not = 1` keeps looping up into the top NOR gate, locking **`Q = 0`** in place! The circuit **remembers `0`**!

| `S` (Set) | `R` (Reset) | Next `Q` | Action |
| :---: | :---: | :---: | :--- |
| `0` | `0` | Keeps previous `Q` | **HOLD (Remember!)** |
| `1` | `0` | `1` | **SET (Store `1`)** |
| `0` | `1` | `0` | **RESET (Store `0`)** |
| `1` | `1` | Forbidden! | Invalid (telling memory to be 0 and 1 at once!) |

To prevent accidental `S = 1, R = 1` glitches and keep millions of memory cells synchronized, engineers wrap a latch inside a **D Flip-Flop** controlled by a **Clock** — a crystal heartbeat ticking billions of times per second (a 3 GHz CPU clock ticks 3 *billion* times per second!). On every sharp rising tick of the clock, the flip-flop takes a crisp snapshot of a single data bit `D` and holds it rock-steady until the next tick!

---

## Circuit Size vs. Circuit Depth (A Sneak Peek at Speed!)

Not all circuits that solve the same problem are created equal. Computer scientists judge circuits by two key scores:

- **Circuit Size:** The *total number of gates* in the circuit (determines chip area, cost, and battery power).
- **Circuit Depth:** The *longest chain of gates* a signal must travel through from input to output (determines **speed** — how long you wait for the final answer!).

Look back at our **4-Bit Ripple-Carry Adder**. Notice why we named it "ripple-carry": `FA 3` cannot finish its answer until `C3` arrives from `FA 2`, which has to wait for `C2` from `FA 1`, which has to wait for `C1` from `FA 0`! Like falling dominoes, an $n$-bit ripple-carry adder has:
- **Size:** proportional to $n$ (great — linear!)
- **Depth:** proportional to $n$ (uh-oh — for a 64-bit CPU, signals wait for 64 stages in a row!).

Can we beat the domino chain? **YES!** Real CPUs use a clever upgrade called a **Carry-Lookahead Adder**. By spending a few *extra* gates to pre-calculate whether whole groups of bits will generate or pass along a carry in parallel, it shrinks the circuit depth from $n$ steps all the way down to roughly $\log_2 n$ steps! For 64 bits, $\log_2 64 = 6$ stages instead of 64 — nearly **10 times faster**!

This trade-off between *how big* (size) and *how fast in parallel* (depth) is a huge theme you will meet again in Complexity Theory (Part V)!

<details><summary>Go Deeper: The Real Math Behind It</summary>

Formally, a **Boolean circuit** is a **Directed Acyclic Graph (DAG)** — a map of one-way arrows with no feedback loops — where input nodes hold variables $x_1, \dots, x_n$, internal nodes are logic gates (each with limited **fan-in**, usually 2 inputs), and designated output nodes produce the final bits.

- **Size** = total number of gate nodes in the DAG.
- **Depth** = length (number of edges/gates) of the longest directed path from any input to any output.

Here is a jaw-dropping discovery Claude Shannon proved in 1949 using pure counting: while friendly problems like adding two $n$-bit numbers take only $O(n)$ gates, there are $2^{2^n}$ possible Boolean functions on $n$ variables — SO astronomically many that **almost every Boolean function requires exponentially huge circuits** (roughly $\frac{2^n}{n}$ gates)! The useful operations humans care about (addition, sorting, graphics) live inside a tiny, precious oasis of simple functions!

</details>

---

## Common Traps (Myth Busters)

> **Myth 1: "In logic, `A OR B` means 'either A or B, not both' — like 'soup or salad.'"**
> **Busted!** Everyday English uses "or" loosely, yet Boolean **OR** is strictly *inclusive*: if both `A = 1` and `B = 1`, then `A OR B = 1`. When you specifically mean "one or the other, NOT both," you must use **XOR** (Exclusive OR)!

> **Myth 2: "A faster circuit must always have fewer gates."**
> **Busted!** Speed depends on **depth** (longest sequential chain), not total **size** (gate count). A Carry-Lookahead Adder uses *more* gates than a Ripple-Carry Adder, yet runs vastly faster because those extra gates work in **parallel**!

---

Now it is your turn to throw real switches! In the interactive **Logic Gates & Full Adder Lab** below, click inputs `A` and `B` across AND, OR, NOT, XOR, and NAND to watch truth tables light up live — then switch to the **1-Bit Full Adder** tab and verify what happens when `A = 1`, `B = 1`, and `C_in = 1`!

<!-- LAB:logic-gates -->

---

## Check Yourself

<!-- QUIZ_START -->
### Q1: If `A = 1` and `B = 1`, what does `A XOR B` output?
- [x] `0`
- [ ] `1`
- [ ] It depends on the clock signal
- [ ] Both `0` and `1` at the same time
> **Hint:** Remember what the "X" in XOR stands for — *Exclusive* OR!
> **Explanation:** `XOR` outputs `1` only when its two inputs are *different*. Since `A` and `B` are both `1` (the same), `1 XOR 1 = 0`.

### Q2: How can you build a `NOT` gate using ONLY a single `NAND` gate?
- [ ] Connect `A` to one input and permanently wire the other input to `0`
- [x] Connect `A` to BOTH inputs of the `NAND` gate, computing `NAND(A, A)`
- [ ] Reverse the output wire so electricity flows backward
- [ ] It is impossible — `NOT` requires at least two `NAND` gates
> **Hint:** Check the truth table of `NAND` on the two rows where both inputs are equal: `(0, 0)` and `(1, 1)`.
> **Explanation:** `NAND(0, 0) = 1` and `NAND(1, 1) = 0`, which flips `A` in every case! (Wiring the other input to `1` also works, whereas wiring it to `0` always outputs `1`.)

### Q3: In a 1-bit Full Adder, if `A = 1`, `B = 1`, and $C_{in} = 1$, what are the outputs `(Sum, C_out)`?
- [ ] `Sum = 0, C_out = 0`
- [ ] `Sum = 0, C_out = 1`
- [ ] `Sum = 1, C_out = 0`
- [x] `Sum = 1, C_out = 1`
> **Hint:** Simply add the three bits in everyday arithmetic ($1 + 1 + 1 = 3$) and write the answer `3` in 2-bit binary!
> **Explanation:** $1 + 1 + 1 = 3$, which is `11` in binary: `1` in the twos place ($C_{out} = 1$) and `1` in the ones place (`Sum = 1`).
<!-- QUIZ_END -->

---

## Chapter Recap & What's Next

- **Boolean logic powers hardware:** `NOT`, `AND`, `OR`, and `XOR` turn `0`s and `1`s into clean logical rules mapped out by truth tables.
- **NAND is universal:** Using nothing but `NAND` gates, you can build `NOT`, `AND`, `OR`, and any digital circuit imaginable.
- **Arithmetic and routing come from gates:** Two gates build a Half Adder, two Half Adders + an OR build a Full Adder, chaining Full Adders builds multi-bit addition, and Multiplexers steer signals like railroad switches.
- **Feedback creates memory:** Looping outputs back to inputs in an SR Latch or clocked D Flip-Flop lets a circuit remember bits over time.
- **Size vs. Depth:** Total gates measure chip size, while the longest sequential path measures speed.

**What's Next:** Congratulations — you just completed **Part I: Foundations**! You know how bits represent the world and how switches process them. Now we launch into **Part II: Information Theory**! Flip to **Chapter 03: Entropy — Measuring Surprise in Bits**, where Claude Shannon plays a game of 20 Questions and discovers how to weigh *uncertainty itself*!
