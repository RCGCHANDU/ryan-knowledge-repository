# The Chemistry Math Survival Kit

> **Big Idea in One Sentence:** Chemistry math is not advanced calculus—it is just seven simple everyday tools (units, powers of 10, honest rounding, unit-canceling, rearranging equations, percentages, and "what power of 10?") that let you connect invisible atoms to measurements you can hold in your hand.

> **When to Use This Guide:** Keep this page open whenever a chapter introduces a new calculation. You do not need to memorize everything here in one sitting—read a tool when you need it, try its quick check, and jump right back to the chemistry!

---

## Why Chemistry Uses Math (And Why You Already Have What It Takes)

Imagine trying to bake a cake with a recipe that just says "mix some flour with some sugar and heat until done." You might get a cake, or you might get a brick. Math is simply the recipe language that tells chemists *how much* of each atom reacts, *how big* molecules are, and *how much* energy flows in or out.

Every single math idea in this entire 24-chapter course builds on basic arithmetic and beginner algebra (grades 7–9). Whenever a scarier-looking symbol shows up—like scientific notation or a logarithm—it is actually a **shortcut** invented to make life easier, not harder. Let's unpack all seven tools, one calm step at a time.

---

## Tool 1: SI Units & Metric Prefixes (Nano to Giga)

### Why Metric Beats Random Units

If you measure distance in inches, feet, yards, and miles, you have to remember random conversion numbers: $12$, $3$, and $1760$. Scientists worldwide use the **SI system** (*Système International*, the modern metric system) because every step is a clean power of $10$. Moving between sizes just slides the decimal point!

Here are the core units you will meet throughout chemistry:

| Quantity | Unit Name | Symbol | Everyday Anchor |
| :--- | :--- | :---: | :--- |
| Length | meter | $\text{m}$ | About the width of a doorway |
| Mass | kilogram (chemists often use gram) | $\text{kg}$ (or $\text{g}$) | $1\text{ g} \approx$ one paperclip; $1\text{ kg} \approx$ a textbook |
| Time | second | $\text{s}$ | One heartbeat at rest |
| Temperature | kelvin (and degrees Celsius) | $\text{K}$ ($^{\circ}\text{C}$) | Water freezes at $0^{\circ}\text{C} = 273.15\text{ K}$ |
| Amount of particles | mole | $\text{mol}$ | A chemist's "super-dozen" (taught in Ch 9!) |
| Volume (derived) | liter (or milliliter) | $\text{L}$ (or $\text{mL}$) | $1\text{ mL} = 1\text{ cm}^3$ (a sugar cube) |

> **Temperature Shortcut (Celsius to Kelvin):**
> $$T(\text{K}) = T(^{\circ}\text{C}) + 273.15$$
> Why does chemistry use **Kelvin**? Because $0^{\circ}\text{C}$ is just where water freezes—temperatures can go negative. **Absolute zero** ($0\text{ K} = -273.15^{\circ}\text{C}$) is the lowest possible temperature where particle thermal motion hits its quantum minimum, so Kelvin is *never* negative! Notice we write $300\text{ K}$ (no degree sign).

### The Metric Prefix Ladder (Giga to Nano—Plus Pico!)

Prefixes attach to the front of any base unit (meter, gram, liter, second, joule) to scale it up or down:

| Prefix | Symbol | Power of 10 | Multiplier | How Many Fit in 1 Base Unit? | Chemistry Scale Example |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **giga-** | $\text{G}$ | $10^9$ | $1{,}000{,}000{,}000$ | $10^{-9}\text{ G}$ | $1\text{ GJ}$ = energy in ~30 L of gasoline |
| **mega-** | $\text{M}$ | $10^6$ | $1{,}000{,}000$ | $10^{-6}\text{ M}$ | $1\text{ MJ}$ = food energy in a light meal |
| **kilo-** | $\text{k}$ | $10^3$ | $1{,}000$ | $0.001\text{ k}$ | $1\text{ kJ}$ = heat to warm 1 cup of water by $1^{\circ}\text{C}$ |
| *(base unit)* | — | $10^0$ | $1$ | $1$ | $1\text{ m}$, $1\text{ g}$, $1\text{ L}$ |
| **deci-** | $\text{d}$ | $10^{-1}$ | $0.1$ | $10\text{ d}$ | $1\text{ dm}^3 = 1\text{ L}$ |
| **centi-** | $\text{c}$ | $10^{-2}$ | $0.01$ | $100\text{ c}$ | $1\text{ cm} \approx$ width of a fingernail |
| **milli-** | $\text{m}$ | $10^{-3}$ | $0.001$ | $1{,}000\text{ m}$ | $1\text{ mL} \approx 20$ drops of water |
| **micro-** | $\mu$ | $10^{-6}$ | $0.000001$ | $1{,}000{,}000\ \mu$ | Red blood cell $\approx 7\ \mu\text{m}$ wide |
| **nano-** | $\text{n}$ | $10^{-9}$ | $0.000000001$ | $10^9\text{ n}$ | Visible light wavelengths: $400\text{–}700\text{ nm}$ |
| **pico-** | $\text{p}$ | $10^{-12}$ | $0.000000000001$ | $10^{12}\text{ p}$ | Chemical bond lengths: $74\text{–}200\text{ pm}$ |

**Worked Example 1:** Room temperature is $25.0^{\circ}\text{C}$, and a green laser has a wavelength of $532\text{ nm}$. Convert the temperature to Kelvin and the wavelength to meters.
1. **Temperature:** $T(\text{K}) = 25.0 + 273.15 = 298.15\text{ K}$ (rounded to one decimal place: $298.2\text{ K}$).
2. **Wavelength:** The prefix **nano-** means $\times 10^{-9}$. Simply swap $\text{n}$ for $\times 10^{-9}$:
   $$532\text{ nm} = 532 \times 10^{-9}\text{ m} = 5.32 \times 10^{-7}\text{ m}$$

**Quick Check 1:** (a) Convert $2.5\text{ kg}$ to grams. (b) Convert $450\text{ mL}$ to liters. (c) Convert $-10.0^{\circ}\text{C}$ to Kelvin.

<details>
<summary>Click to check Tool 1 answers</summary>

- **(a)** $\text{kilo-} = 1000$, so $2.5\text{ kg} \times 1000\text{ g/kg} = 2500\text{ g}$ (or $2.5 \times 10^3\text{ g}$).
- **(b)** $1000\text{ mL} = 1\text{ L}$, so $450\text{ mL} \div 1000 = 0.450\text{ L}$.
- **(c)** $T(\text{K}) = -10.0 + 273.15 = 263.15\text{ K} \approx 263.2\text{ K}$.

</details>

---

## Tool 2: Scientific Notation (Taming Tiny & Huge Numbers)

Atoms are absurdly tiny, and there are absurdly many of them. The radius of a carbon atom is about $0.000000000077\text{ m}$, and a single drop of water holds roughly $1{,}670{,}000{,}000{,}000{,}000{,}000{,}000$ molecules. Writing out all those zeros is slow and practically begs for a counting mistake.

**Scientific notation** packages any number into two tidy parts:

$$a \times 10^b \quad \text{where } 1 \le a < 10 \text{ and } b \text{ is a whole number (positive, negative, or zero)}$$

- **Positive exponent ($b > 0$) = BIG number ($\ge 10$).** Each $+1$ moves the decimal point one spot to the **right** when expanding.
  - $6.022 \times 10^{23}$ means $6.022$ with the decimal moved $23$ places right.
- **Negative exponent ($b < 0$) = TINY number (between $0$ and $1$).** Each $-1$ moves the decimal point one spot to the **left** when expanding.
  - **Watch out!** A negative exponent does *not* make the number negative! $10^{-3} = \frac{1}{10^3} = 0.001$, which is still positive—just very small.

### Multiplying and Dividing in Scientific Notation

Here is the real magic of powers of 10:
- **To multiply:** Multiply the front numbers, and **add** the exponents.
  $$(a \times 10^m)(c \times 10^n) = (a \times c) \times 10^{m + n}$$
- **To divide:** Divide the front numbers, and **subtract** the exponents (top minus bottom).
  $$\frac{a \times 10^m}{c \times 10^n} = \left(\frac{a}{c}\right) \times 10^{m - n}$$
- **Final tidy-up:** If your front number is $\ge 10$ or $< 1$, shift the decimal point and adjust the exponent to match. (Make front number $10\times$ smaller $\rightarrow$ add $+1$ to exponent; make front number $10\times$ bigger $\rightarrow$ subtract $1$ from exponent.)

**Worked Example 2:** Calculate $(4.0 \times 10^5) \times (3.0 \times 10^{-2})$ and $\frac{6.0 \times 10^{-4}}{2.0 \times 10^{-7}}$.
1. **Multiply:**
   - Front numbers: $4.0 \times 3.0 = 12$.
   - Exponents: $5 + (-2) = 3$.
   - Together: $12 \times 10^3$. Tidy up ($12$ is too big!): $12 = 1.2 \times 10^1$, so $1.2 \times 10^{1+3} = 1.2 \times 10^4$.
2. **Divide:**
   - Front numbers: $6.0 \div 2.0 = 3.0$.
   - Exponents: $-4 - (-7) = -4 + 7 = +3$. (Subtracting a negative adds!)
   - Answer: $3.0 \times 10^3$.

> **Calculator Lifesaver (The `EE` / `EXP` Trap!):**
> Never type `6.0 ÷ 2.0 × 10 ^ -7` into a calculator without parentheses—the calculator divides by `2.0` and then *multiplies* the whole answer by $10^{-7}$, putting you off by a factor of $10^{14}$! Instead, use your calculator's **`EE`**, **`EXP`**, or **`×10ˣ`** key: type `6.0 EE -4 ÷ 2.0 EE -7`. That glues the coefficient and exponent into one unbreakable unit.

**Quick Check 2:** (a) Write $0.000042$ in scientific notation. (b) Expand $3.5 \times 10^4$. (c) Compute $\frac{8.0 \times 10^6}{4.0 \times 10^{-2}}$.

<details>
<summary>Click to check Tool 2 answers</summary>

- **(a)** Move the decimal $5$ places right to land between $4$ and $2$. Since the original number is tiny, the exponent is negative: $4.2 \times 10^{-5}$.
- **(b)** Move the decimal $4$ places right: $35{,}000$.
- **(c)** $(8.0 \div 4.0) \times 10^{6 - (-2)} = 2.0 \times 10^8$.

</details>

---

## Tool 3: Significant Figures (Being Honest About Your Measuring Tool)

### Why Significant Figures Exist

Suppose you measure a pencil with a cheap school ruler marked only in centimeters and record $14.3\text{ cm}$ (you are certain of the $14$, and you carefully estimated the $.3$). Now suppose you divide that length by $3$ on your calculator and see `4.766666667 cm`.

Writing `4.766666667 cm` is a tiny scientific fib! It claims you measured the pencil down to the width of a single atom using a plastic ruler. **Significant figures** (or **sig figs**) are the meaningful digits in a measurement—all the digits you know for sure, plus **one** final estimated digit. They keep your math honest.

### The 4 Simple Rules for Counting Sig Figs

1. **Non-zero digits ($1\text{–}9$) ALWAYS count.** (`247` has **3** sig figs.)
2. **Sandwiched zeros (trapped between non-zero digits) ALWAYS count.** (`1005` has **4** sig figs; `3.04` has **3**.)
3. **Leading zeros (before the first non-zero digit) NEVER count.** They only hold the decimal place! (`0.0052` has **2** sig figs—write it as $5.2 \times 10^{-3}$ and those placeholder zeros vanish!)
4. **Trailing zeros (at the right end) count ONLY IF there is a visible decimal point.**
   - `25.00` has **4** sig figs (the measuring scale really read `.00`!).
   - `0.040` has **2** sig figs (the leading zeros don't count, the trailing `0` after the decimal does).
   - `1500` (no decimal point) is ambiguous and usually treated as **2** sig figs. Want to show it has **3** sig figs? Use scientific notation: $1.50 \times 10^3$!

> **Exact Numbers Never Limit You:** Counted items (like "$3$ water molecules"), exact definitions ($1\text{ m} = 100\text{ cm}$ exactly), and numbers in chemical formulas ($\text{H}_2\text{O}$ has *exactly* $2$ hydrogens) have **infinite** sig figs. Ignore them when deciding how to round.

### The Two Rounding Rules for Calculations

| Operation | Rule | Example |
| :--- | :--- | :--- |
| **Multiply or Divide** | Keep the fewest **total sig figs** among your measured inputs. | $2.50\text{ cm} \times 3.1\text{ cm} = 7.75\text{ cm}^2 \rightarrow \mathbf{7.8\text{ cm}^2}$ (limited by `3.1`, 2 sig figs) |
| **Add or Subtract** | Keep the fewest **decimal places** among your measured inputs. | $12.52\text{ g} + 3.1\text{ g} = 15.62\text{ g} \rightarrow \mathbf{15.6\text{ g}}$ (limited by `3.1`, 1 decimal place) |

**Pro Tip (No Premature Rounding):** In a multi-step calculation, keep 1–2 extra digits on your calculator during middle steps, and round to the right sig figs **only at the final answer**. That prevents tiny rounding errors from piling up.

**Worked Example 3:** You weigh a beaker ($45.12\text{ g}$), pour in salt, and weigh it again ($51.4\text{ g}$). What is the mass of the salt? Then suppose the salt's volume is $2.91\text{ cm}^3$; find its density ($D = \frac{m}{V}$).
1. **Subtract (match decimal places):** $51.4\text{ g} - 45.12\text{ g} = 6.28\text{ g}$. Because $51.4$ has only **1 decimal place**, the mass is $6.3\text{ g}$ (2 sig figs). (For the next step, we can hold onto $6.28$ as a guard digit, noting it carries 2 sig figs.)
2. **Divide (match total sig figs):**
   $$D = \frac{6.28\text{ g}}{2.91\text{ cm}^3} = 2.158\dots\text{ g/cm}^3 \rightarrow \mathbf{2.2\text{ g/cm}^3}$$
   Why 2 sig figs? Because the numerator had 2 significant figures ($6.3$) while the denominator had 3 ($2.91$). The weaker measurement sets the limit.

**Quick Check 3:** Count the sig figs in (a) `0.03080`, (b) `4050`, and (c) calculate $14.25\text{ m} \div 2.5\text{ s}$ with proper sig figs.

<details>
<summary>Click to check Tool 3 answers</summary>

- **(a)** `0.03080` has **4** sig figs (`3`, sandwiched `0`, `8`, and trailing `0` with a decimal point; the two leading zeros do not count).
- **(b)** `4050` has **3** sig figs (`4`, sandwiched `0`, `5`; trailing `0` without a decimal point is not counted).
- **(c)** $14.25 \div 2.5 = 5.7\text{ m/s}$. Since `2.5` has **2** sig figs, the final answer is **$5.7\text{ m/s}$** (2 sig figs).

</details>

---

## Tool 4: Dimensional Analysis (The Railroad-Track Superpower)

If you learn only *one* problem-solving habit from this entire kit, make it **dimensional analysis** (also called the **factor-label** or **railroad-track method**). Students love it because you never have to guess *"Wait—do I multiply or divide here?!"* The units tell you automatically!

### Why It Works: Multiplying by Clever Forms of 1

Every conversion fact is an equality. For example:
$$1\text{ hour} = 60\text{ minutes}$$

If you divide something by an equal quantity, the fraction equals **$1$**:
$$\frac{60\text{ min}}{1\text{ hr}} = 1 \qquad \text{and} \qquad \frac{1\text{ hr}}{60\text{ min}} = 1$$

Because multiplying any measurement by $1$ never changes its actual size, you can chain as many of these **conversion factors** together as you like. You simply flip each fraction so the **unwanted unit sits on the opposite side (top vs. bottom)** and cancels out cleanly!

```text
  Start with      Flip so "unwanted" cancels      Only "wanted"
  what you know       diagonally!                  survives!

   3.5 hr    |   60 min   |   60 s
 ------------+------------+----------  =  3.5 x 60 x 60 s  =  12,600 s
     1       |    1 hr    |   1 min
       ^            ^
       |__ cancels _|   (and "min" cancels "min" too!)
```

### Step-by-Step Blueprint

1. **Identify your starting value** (with its unit) and your **target unit**.
2. **Map the bridge** of conversion equalities connecting start to target.
3. **Build the railroad tracks:** put the unit you want to cancel in the denominator, and the next unit in the numerator.
4. **Cancel matching units** across top and bottom—if the surviving unit isn't your target unit, you caught a flip error *before* touching your calculator!
5. **Compute:** multiply everything across the top, divide by everything across the bottom, and round to proper sig figs.

**Worked Example 4 (Multi-Step Chemistry Preview):** Gold has a density of $19.3\text{ g/cm}^3$. What is the mass in **kilograms** of a solid gold bar whose volume is $0.250\text{ L}$? *(Recall $1\text{ L} = 1000\text{ mL}$ and $1\text{ mL} = 1\text{ cm}^3$.)*

- **Map:** $\text{L} \rightarrow \text{cm}^3 \rightarrow \text{g} \rightarrow \text{kg}$
- **Tracks:**
  $$0.250\text{ L} \times \frac{1000\text{ cm}^3}{1\text{ L}} \times \frac{19.3\text{ g}}{1\text{ cm}^3} \times \frac{1\text{ kg}}{1000\text{ g}}$$
- **Cancel units:** $\text{L}$ cancels $\text{L}$, $\text{cm}^3$ cancels $\text{cm}^3$, $\text{g}$ cancels $\text{g}$. Only $\text{kg}$ remains!
- **Notice a sweet math bonus:** the $1000$ on top and the $1000$ on bottom even cancel each other!
- **Compute:** $0.250 \times 19.3\text{ kg} = 4.825\text{ kg} \rightarrow \mathbf{4.83\text{ kg}}$ (3 sig figs).

> **Watch Out for Squared or Cubed Units!**
> Because $1\text{ m} = 100\text{ cm}$, how many $\text{cm}^3$ are in $1\text{ m}^3$? Not $100$! A cube $1\text{ m}$ on each side is $100\text{ cm} \times 100\text{ cm} \times 100\text{ cm} = 100^3\text{ cm}^3 = 1{,}000{,}000\text{ cm}^3$ ($10^6\text{ cm}^3$). Whenever a unit is cubed, cube the *entire* conversion factor: $\left(\frac{100\text{ cm}}{1\text{ m}}\right)^3 = \frac{10^6\text{ cm}^3}{1\text{ m}^3}$.

**Quick Check 4:** A car travels at $25\text{ m/s}$. Use dimensional analysis to convert this speed to kilometers per hour ($\text{km/h}$).

<details>
<summary>Click to check Tool 4 answer</summary>

Convert meters to kilometers (top) and seconds to hours (bottom, using $1\text{ h} = 3600\text{ s}$):
$$\frac{25\text{ m}}{1\text{ s}} \times \frac{1\text{ km}}{1000\text{ m}} \times \frac{3600\text{ s}}{1\text{ h}} = \frac{25 \times 3600}{1000}\text{ km/h} = \mathbf{90\text{ km/h}}$$
(2 sig figs; written unambiguously as $9.0 \times 10^1\text{ km/h}$.)

</details>

---

## Tool 5: Ratios, Proportions & Rearranging Formulas

### Reading Relationships Inside Any Formula

Before plugging numbers into a chemistry formula, read the story it tells:
- **Direct proportion:** When two quantities sit on opposite sides and both are in the numerator (like $P$ and $T$ in $PV = nRT$), doubling one doubles the other (holding everything else constant).
- **Inverse proportion:** When two quantities are multiplied together on the *same* side (like $P$ and $V$ in $PV = nRT$), doubling one cuts the other in **half**—squeeze a balloon to half its volume, and the pressure inside doubles!

### Rearranging Formulas Without Guessing

Forget memorizing three separate versions of $D = \frac{m}{V}$ or five versions of $PV = nRT$. You only need **one** rule—the **Balance Rule of Algebra**:

> **Whatever operation you apply to one side of the `=` sign, apply the exact same operation to the other side, choosing the inverse operation to peel away neighbors from your target letter.**

- Addition $\leftrightarrow$ Subtraction
- Multiplication $\leftrightarrow$ Division

#### Example A: Rearranging $D = \frac{m}{V}$
1. **Solve for $m$ (mass):** $m$ is being divided by $V$. Multiply both sides by $V$:
   $$D \cdot V = \frac{m}{V} \cdot V \quad \Longrightarrow \quad m = D \cdot V$$
2. **Solve for $V$ (volume):** Notice $V$ is trapped in the **denominator**! Never try to solve for a letter while it is on the bottom. First multiply both sides by $V$ to bring it upstairs ($D \cdot V = m$), then divide both sides by $D$:
   $$V = \frac{m}{D}$$

#### Example B: Rearranging the Ideal Gas Law ($PV = nRT$)
You will meet $PV = nRT$ in Chapter 8 (Pressure $\times$ Volume $=$ moles $\times$ gas constant $\times$ Kelvin Temperature). Watch how cleanly it rearranges for *any* variable:
- **Solve for $V$:** $V$ is multiplied by $P$. Divide both sides by $P$:
  $$V = \frac{nRT}{P}$$
- **Solve for $T$:** $T$ is multiplied by $nR$. Divide both sides by $nR$:
  $$T = \frac{PV}{nR}$$
- **Solve for $n$:** $n$ is multiplied by $RT$. Divide both sides by $RT$:
  $$n = \frac{PV}{RT}$$

**Worked Example 5:** Using $PV = nRT$, find the temperature $T$ (in Kelvin) if $P = 2.00\text{ atm}$, $V = 12.3\text{ L}$, $n = 1.00\text{ mol}$, and $R = 0.0821\frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}$.
1. **Rearrange first (with letters only!):** $T = \frac{PV}{nR}$.
2. **Substitute numbers WITH units:**
   $$T = \frac{(2.00\text{ atm})(12.3\text{ L})}{(1.00\text{ mol})\left(0.0821\frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}\right)}$$
3. **Check unit cancellation:** $\text{atm}$, $\text{L}$, and $\text{mol}$ all cancel, leaving $\frac{1}{1/\text{K}} = \text{K}$!
4. **Calculate:** $T = \frac{24.6}{0.0821}\text{ K} = 299.63\dots\text{ K} \rightarrow \mathbf{300.\text{ K}}$ (or $3.00 \times 10^2\text{ K}$, 3 sig figs).

**Quick Check 5:** Rearrange the dilution formula $M_1 V_1 = M_2 V_2$ to solve for $V_1$, then find $V_1$ if $M_1 = 6.0\text{ M}$, $M_2 = 1.5\text{ M}$, and $V_2 = 200.\text{ mL}$.

<details>
<summary>Click to check Tool 5 answer</summary>

Divide both sides by $M_1$:
$$V_1 = \frac{M_2 V_2}{M_1} = \frac{(1.5\text{ M})(200.\text{ mL})}{6.0\text{ M}} = \frac{300}{6.0}\text{ mL} = \mathbf{50.\text{ mL}} \text{ (2 sig figs)}$$

</details>

---

## Tool 6: Percentages & Percent Error

"Percent" literally means *"per hundred"* (from Latin *per centum*). Every percentage formula in chemistry is the same friendly fraction:

$$\text{Percentage} = \frac{\text{Part}}{\text{Whole}} \times 100\%$$

You will use this same skeleton in three classic chemistry spots:
1. **Percent Composition (Part 3):** What fraction of a molecule's mass comes from one element?
   $$\%\text{ element} = \frac{\text{Mass of element in formula}}{\text{Total mass of formula}} \times 100\%$$
2. **Percent Yield (Part 3):** How much product did you actually make compared to the maximum theoretical prediction?
   $$\%\text{ yield} = \frac{\text{Actual yield}}{\text{Theoretical yield}} \times 100\%$$
3. **Percent Error (Lab Work):** How close was your experimental measurement to the accepted textbook value? (The vertical bars $| \dots |$ mean **absolute value**—ignore any minus sign.)
   $$\%\text{ error} = \frac{|\text{Measured} - \text{Accepted}|}{\text{Accepted}} \times 100\%$$

**Worked Example 6:** In lab, you measure the density of aluminum as $2.62\text{ g/cm}^3$. The accepted density is $2.70\text{ g/cm}^3$. What is your percent error?
1. Subtract: $|2.62 - 2.70| = |-0.08| = 0.08\text{ g/cm}^3$ (note: 2 decimal places leaves 1 sig fig in $0.08$, or keep 2 digits if your teacher allows—let's watch the sig figs carefully!).
2. Divide by the accepted value and multiply by $100\%$:
   $$\%\text{ error} = \frac{0.08}{2.70} \times 100\% = 2.96\% \approx \mathbf{3\%} \text{ (1 sig fig from } 0.08\text{; } 2.96\% \text{ unrounded)}$$
   Not bad at all—within $3\%$ of the textbook value!

**Quick Check 6:** A $20.0\text{ g}$ sample of pure table salt ($\text{NaCl}$) contains $7.87\text{ g}$ of sodium ($\text{Na}$). What percentage of the salt's mass is sodium?

<details>
<summary>Click to check Tool 6 answer</summary>

$$\%\text{ Na} = \frac{7.87\text{ g}}{20.0\text{ g}} \times 100\% = 39.35\% \rightarrow \mathbf{39.4\%} \text{ (3 sig figs)}$$

</details>

---

## Tool 7: Demystifying Base-10 Logarithms (Just "What Power of 10?")

If you have not seen **logarithms** in school math yet, take a deep breath—you are about to discover they are one of the simplest ideas in all of algebra.

Whenever you see $\log_{10}(x)$ (usually written just as $\log(x)$ on your calculator), read it aloud as this single English question:

> **"What power do I put on $10$ to get $x$?"**

That's the whole secret! Look at this table and watch the pattern click:

| Number ($x$) | Written as a Power of 10 | $\log_{10}(x)$ ("What power of 10?") |
| :---: | :---: | :---: |
| $1{,}000$ | $10^3$ | $3$ |
| $100$ | $10^2$ | $2$ |
| $10$ | $10^1$ | $1$ |
| $1$ | $10^0$ | $0$ |
| $0.1$ | $10^{-1}$ | $-1$ |
| $0.01$ | $10^{-2}$ | $-2$ |
| $0.0000001$ | $10^{-7}$ | $-7$ |

### Why Chemists Love Logs: The pH Scale!

In Chapter 15 (Acids & Bases), you will measure the concentration of hydrogen ions, written $[\text{H}^+]$. In everyday liquids, $[\text{H}^+]$ ranges from $1\text{ M}$ ($10^0$) in strong battery acid all the way down to $0.00000000000001\text{ M}$ ($10^{-14}$) in strong drain cleaner!

Saying *"My lemon juice has a hydrogen ion concentration of $1 \times 10^{-2}$ molar"* is clunky. So Danish chemist Søren Sørensen invented **pH**:

$$\text{pH} = -\log_{10}[\text{H}^+]$$

Watch what that minus sign does to $1 \times 10^{-2}$:
1. Ask: "What power of $10$ gives $10^{-2}$?" Answer: **$-2$**.
2. Apply the minus sign in front: $-(-2) = \mathbf{2}$!

Suddenly, an awkward $0.01$ becomes a cozy $\text{pH} = 2$. Pure water has $[\text{H}^+] = 1 \times 10^{-7}\text{ M}$, so its $\text{pH} = -(-7) = \mathbf{7}$!

### Two Huge Insights from Logs

1. **Every $1$-unit step on a log scale is a $10\times$ jump!**
   - Lemon juice ($\text{pH } 2$) is **$10$ times** more acidic than vinegar ($\text{pH } 3$), and **$10^2 = 100$ times** more acidic than tomato juice ($\text{pH } 4$).
   - A solution at $\text{pH } 3$ is **$10^{7-3} = 10^4 = 10{,}000$ times** more acidic than pure water ($\text{pH } 7$)!
2. **Going backward (the "antilog"):** If you know the $\text{pH}$ and want $[\text{H}^+]$, just put $-\text{pH}$ back as the exponent on $10$:
   $$[\text{H}^+] = 10^{-\text{pH}}$$

### What If the Number Isn't an Exact Power of 10?

What is $\log_{10}(50)$? Since $50$ sits between $10^1 = 10$ and $10^2 = 100$, the exponent must sit between $1$ and $2$. Tap `log(50)` on a calculator: you get $1.699$—meaning $10^{1.699} \approx 50$.

**Worked Example 7:** A sample of soda has $[\text{H}^+] = 2.5 \times 10^{-3}\text{ M}$. Find its $\text{pH}$ (and estimate it in your head *before* using a calculator!).
1. **Mental estimate:** $2.5 \times 10^{-3}$ is a little larger than $1 \times 10^{-3}$ ($\text{pH } 3$) and smaller than $1 \times 10^{-2}$ ($\text{pH } 2$). So the $\text{pH}$ MUST be between $2$ and $3$!
2. **Calculator check:**
   $$\text{pH} = -\log_{10}(2.5 \times 10^{-3}) = -(-2.602\dots) = \mathbf{2.60}$$
   *(Fun log sig-fig rule for later: in a logarithm, only the digits **after** the decimal point count as sig figs—the `2` before the decimal just records the exponent! Since $2.5$ has 2 sig figs, $\text{pH} = 2.60$ has 2 digits after the decimal.)*

**Quick Check 7:** (a) Without a calculator, find $\log_{10}(10^{-5})$. (b) What is the $\text{pH}$ of a solution with $[\text{H}^+] = 1.0 \times 10^{-4}\text{ M}$? (c) How many times more acidic is $\text{pH } 2$ than $\text{pH } 5$?

<details>
<summary>Click to check Tool 7 answers</summary>

- **(a)** $\log_{10}(10^{-5}) = \mathbf{-5}$ (because $-5$ is the power on $10$).
- **(b)** $\text{pH} = -\log_{10}(1.0 \times 10^{-4}) = -(-4.00) = \mathbf{4.00}$.
- **(c)** The difference is $5 - 2 = 3$ pH units. Each unit is a factor of $10$, so $10^3 = \mathbf{1{,}000\text{ times}}$ more acidic!

</details>

---

## Pocket Reference: Your 7-Tool Cheat Card

| Tool | Core Formula / Rule | Fast Sanity Check |
| :--- | :--- | :--- |
| **1. Metric & Kelvin** | $\text{G}(10^9)\ \text{M}(10^6)\ \text{k}(10^3)\ \text{c}(10^{-2})\ \text{m}(10^{-3})\ \mu(10^{-6})\ \text{n}(10^{-9})$; $T(\text{K}) = T(^{\circ}\text{C}) + 273.15$ | Smaller unit $\rightarrow$ bigger number! ($1\text{ m} = 100\text{ cm}$) |
| **2. Sci. Notation** | $a \times 10^b$ ($1 \le a < 10$); multiply $\rightarrow$ add exp., divide $\rightarrow$ subtract exp. | Negative exponent = tiny positive fraction, NOT a negative number! |
| **3. Sig Figs** | Leading zeros never count; trailing zeros count only with a decimal. $\times/\div$: fewest sig figs; $+/-$: fewest decimal places. | Round only at the very end! |
| **4. Dim. Analysis** | Multiply by conversion fractions $= 1$ so unwanted units cancel diagonally. | Check surviving unit before pushing `=`! |
| **5. Rearranging** | Do the same inverse operation to both sides; pull bottom variables up first. | Plug simple numbers (like $6 = 12/2$) to test your rearranged formula! |
| **6. Percentages** | $\frac{\text{Part}}{\text{Whole}} \times 100\%$; $\% \text{ error} = \frac{\text{abs}(\text{Meas.} - \text{Acc.})}{\text{Acc.}} \times 100\%$ | Percent composition parts must add up to $100\%$! |
| **7. Base-10 Logs** | $\log_{10}(10^k) = k$; $\text{pH} = -\log_{10}[\text{H}^+]$; $[\text{H}^+] = 10^{-\text{pH}}$ | Every $1$ pH step = $10\times$ change in $[\text{H}^+]$. |

**Ready to jump back into the course?** Whenever math appears in Part 1 through Part 7, flip right back here for a 30-second refresher—you've got every tool you need!
