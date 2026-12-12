# Module 09: The Math Behind the Curtain — From Bathtubs to Calculus

> **Navigation:** [← Module 08: Famous Real-World Models](./08-famous-real-world-models.md) | [Course Map](./README.md) | [Interactive Lab](./lab.html) | [Module 10: How to Build & Test Models →](./10-how-to-build-and-test-models.md)
>
> **Estimated Read Time:** ~14 minutes

> **Big Idea in One Sentence:** Every computer simulation in System Dynamics—and the core secret of college calculus—is just one simple bathtub recipe repeated over and over in tiny slices of time: **New Stock = Old Stock + (Inflow − Outflow) × dt**.

---

## The Flipbook Secret Behind Every Video Game (and Simulation)

Have you ever wondered how a video game knows *exactly* where a falling Minecraft block or a drifting race car should be every fraction of a second, even when gravity, wind, and friction are all pulling on it at the same time?

The computer does **not** solve giant, terrifying chalkboard formulas in one gulp. Instead, it cheats like a flipbook artist!

A movie looks smooth because it flashes 24 still pictures per second. A video game looks smooth because it freezes time into tiny slices—usually $1/60$ of a second—moves every object a tiny bit using basic addition and multiplication, and then takes the next step. Repeat 60 times a second, and smooth motion appears as if by magic!

System Dynamics simulators work the exact same way. In Modules 01 through 08, you learned how to read stocks, flows, feedback loops, delays, and classic models like Rabbits & Foxes and Epidemics. Now, Ryan, it is time to pull back the curtain and see the tiny, surprisingly friendly math engine running underneath *all* of them.

Best of all: by the end of this module, you are going to understand the heart of **differential equations** and **integrals**—ideas most students do not meet until AP Calculus or college!

---

## 1. The Master Recipe: Euler Integration

In the 1700s, a Swiss mathematician named **Leonhard Euler** (pronounced *"OY-ler"*, not *"YOO-ler"*) noticed a brilliant trick for predicting how changing quantities behave over time.

Instead of trying to jump straight from "right now" to "three years from now," Euler said: **freeze the flow rates for one short slice of time, update the stock, and repeat.**

We call that slice of time **`dt`** (spoken *"dee-tee"*, short for *delta-t*, meaning a small chunk of time—like 1 minute, 0.5 years, or 0.1 seconds).

Here is the **Master Recipe**—known formally as **Euler Integration** (or Euler's Method):

$$\text{New Stock} = \text{Old Stock} + (\text{Inflow} - \text{Outflow}) \times dt$$

Or written with symbols, where $S(t)$ is the stock at time $t$:

$$S(t + dt) = S(t) + \big(\text{Inflow}(t) - \text{Outflow}(t)\big) \times dt$$

Look closely at every single piece of that equation:
1. **$\text{Inflow} - \text{Outflow}$** is the **Net Flow** (how fast the stock is rising or falling per unit of time, like liters per minute or rabbits per year).
2. Multiplying **Net Flow $\times\ dt$** tells you the **Net Change** during that tiny time slice (units cancel cleanly: $\frac{\text{stuff}}{\text{time}} \times \text{time} = \text{stuff}$!).
3. Adding that change to **Old Stock** gives you the **New Stock**!

Every single tick of a simulation clock just runs this simple four-step loop:

```mermaid
flowchart LR
    A["1. Read Old Stock"] --> B["2. Compute Inflow and Outflow"]
    B --> C["3. Net Change = (Inflow - Outflow) x dt"]
    C --> D["4. New Stock = Old Stock + Net Change"]
    D -->|"Advance clock by dt"| A
```

That's it! No magic wand. Just addition, subtraction, and multiplication—repeated faithfully step by step. Let's test it by hand on two classic systems: one **Reinforcing** loop and one **Balancing** loop!

---

## 2. Worked Example A: Compounding Rabbits (or Allowance) — A Reinforcing Loop

Imagine Ryan starts a rabbit sanctuary with **100 rabbits** (and note: the exact same math works for a **100-dollar** savings account earning 20% annual interest—just swap "rabbits" for "dollars"!).

Suppose the rabbit population grows at a fractional rate of **$r = 0.20$ per year** (20% per year), with zero rabbits leaving ($\text{Outflow} = 0$):
- **Initial Stock:** $S(0) = 100\text{ rabbits}$
- **Inflow (Birth Rate):** $\text{Inflow} = 0.20 \times \text{Stock}$ (rabbits per year)
- **Outflow:** $0$

### Round 1: Big Time Steps ($dt = 1\text{ year}$)

Let's simulate 3 years using a big chunky time step of **$dt = 1\text{ year}$**:

| Time Step | Old Stock (rabbits) | Inflow $= 0.20 \times \text{Old}$ (rabbits/yr) | Net Change $= \text{Inflow} \times dt$ | New Stock (rabbits) |
| :--- | :---: | :---: | :---: | :---: |
| Year $0 \to 1$ | $100.00$ | $20.00$ | $+20.00 \times 1 = +20.00$ | **$120.00$** |
| Year $1 \to 2$ | $120.00$ | $24.00$ | $+24.00 \times 1 = +24.00$ | **$144.00$** |
| Year $2 \to 3$ | $144.00$ | $28.80$ | $+28.80 \times 1 = +28.80$ | **$172.80$** |

Notice how the inflow itself gets bigger every year ($20 \to 24 \to 28.80$) because the stock got bigger—that's the **Reinforcing (`R`) loop** in action!

> **Pause & Predict #1:** Wait a second! In real life, baby rabbits aren't all born on New Year's Eve. Rabbits born in March start having their own babies before December! Suppose we slice time more finely and cut our time step in half to **$dt = 0.5\text{ years}$** (updating every 6 months instead of once a year). Will our rabbit count at Year 3 come out **BIGGER** or **SMALLER** than $172.80$? Why?
>
> <details>
> <summary>Check your prediction</summary>
>
> **BIGGER!** When $dt = 1\text{ year}$, Euler freezes the birth rate at $20\text{ rabbits/yr}$ for the entire first year, pretending that rabbits born in the spring don't contribute any new births until Year 2. Cutting $dt$ to $0.5\text{ years}$ lets the simulator update the stock halfway through each year, so the reinforcing snowball compounds sooner!
>
> </details>

### Round 2: Smaller Time Steps ($dt = 0.5\text{ years}$)

Let's check your prediction! Now we take **6 half-year steps** to reach Year 3. At each step, $\text{Net Change} = (0.20 \times \text{Old Stock}) \times 0.5 = 0.10 \times \text{Old Stock}$:

| Time Step | Old Stock (rabbits) | Inflow $= 0.20 \times \text{Old}$ (rabbits/yr) | Net Change $= \text{Inflow} \times 0.5$ | New Stock (rabbits) |
| :--- | :---: | :---: | :---: | :---: |
| Year $0.0 \to 0.5$ | $100.0000$ | $20.0000$ | $+10.0000$ | **$110.0000$** |
| Year $0.5 \to 1.0$ | $110.0000$ | $22.0000$ | $+11.0000$ | **$121.0000$** |
| Year $1.0 \to 1.5$ | $121.0000$ | $24.2000$ | $+12.1000$ | **$133.1000$** |
| Year $1.5 \to 2.0$ | $133.1000$ | $26.6200$ | $+13.3100$ | **$146.4100$** |
| Year $2.0 \to 2.5$ | $146.4100$ | $29.2820$ | $+14.6410$ | **$161.0510$** |
| Year $2.5 \to 3.0$ | $161.0510$ | $32.2102$ | $+16.1051$ | **$177.1561$** |

Look what happens as we keep shrinking $dt$ smaller and smaller toward continuous real-world time:

| Time Step ($dt$) | Steps to Reach Year 3 | Simulated Rabbits at Year 3 | Error vs. Exact Continuous Curve |
| :--- | :---: | :---: | :---: |
| $dt = 1.0\text{ yr}$ | 3 steps | $172.80$ | $-9.41$ (underestimates) |
| $dt = 0.5\text{ yr}$ | 6 steps | $177.16$ | $-5.06$ (closer!) |
| $dt = 0.1\text{ yr}$ | 30 steps | $181.14$ | $-1.08$ (almost spot on!) |
| **Continuous ($dt \to 0$)** | **Infinite slices** | **$182.21$** ($100 \times e^{0.6}$) | **$0.00$ (Exact!)** |

Every time we shrink $dt$, our simple stair-step arithmetic sneaks closer and closer to the exact continuous curve!

---

## 3. Worked Example B: Hot Cocoa Cooling Down — A Balancing Loop

Now let's test the Master Recipe on a **Balancing (`B`) loop**!

Suppose Ryan pours a steaming mug of hot cocoa at **$80^\circ\text{C}$** and sets it on a table in a cozy **$20^\circ\text{C}$** room. Heat flows out faster when the cocoa is piping hot (big temperature gap) and slows down as the cocoa nears room temperature (tiny gap).

- **Initial Stock:** $\text{Temp}(0) = 80^\circ\text{C}$
- **Goal (Room Temp):** $20^\circ\text{C}$
- **Time Constant ($\tau$):** $5\text{ minutes}$ (meaning at every instant, the mug loses $1/5$ of its remaining temperature gap per minute!)
- **Inflow:** $0^\circ\text{C/min}$
- **Outflow (Cooling Rate):** $\text{Outflow} = \dfrac{\text{Temp} - 20}{5}$ ($^\circ\text{C}$ per minute)

Let's calculate **5 exact steps** with **$dt = 1\text{ minute}$**:

| Time Step | Old Temp ($^\circ\text{C}$) | Gap $= \text{Old} - 20$ ($^\circ\text{C}$) | Outflow $= \text{Gap} / 5$ ($^\circ\text{C/min}$) | Net Change $= -\text{Outflow} \times 1$ | New Temp ($^\circ\text{C}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Min $0 \to 1$ | $80.0000$ | $60.0000$ | $12.0000$ | $-12.0000$ | **$68.0000$** |
| Min $1 \to 2$ | $68.0000$ | $48.0000$ | $9.6000$ | $-9.6000$ | **$58.4000$** |
| Min $2 \to 3$ | $58.4000$ | $38.4000$ | $7.6800$ | $-7.6800$ | **$50.7200$** |
| Min $3 \to 4$ | $50.7200$ | $30.7200$ | $6.1440$ | $-6.1440$ | **$44.5760$** |
| Min $4 \to 5$ | $44.5760$ | $24.5760$ | $4.9152$ | $-4.9152$ | **$39.6608$** |

Look at that smooth **Goal-Seeking** curve! In Minute 1 the cocoa drops a big $12.00^\circ\text{C}$, while in Minute 5 it only drops $4.92^\circ\text{C}$.

For comparison, the exact continuous temperature at Minute 5 is $20 + 60 e^{-5/5} \approx \mathbf{42.07^\circ\text{C}}$. Notice an awesome pattern:
- On a **Reinforcing** curve (rabbits), Euler with a big $dt$ *underestimates* growth because it freezes a rising inflow too low.
- On a **Balancing** cooling curve (hot cocoa), Euler with a big $dt$ *overestimates* cooling ($39.66^\circ\text{C}$ instead of $42.07^\circ\text{C}$) because it freezes a falling outflow too high!

*(Bonus cool fact: in continuous time, after exactly one Time Constant $\tau = 5\text{ min}$, a goal-seeking system closes about **$63.2\%$** of its initial gap—here $63.2\%$ of $60^\circ\text{C}$ is $37.93^\circ\text{C}$, leaving $80 - 37.93 = 42.07^\circ\text{C}$!)*

---

## 4. The Secret Shortcut to College Calculus!

Ready for a huge confidence boost, Ryan? You just did numerical calculus without even realizing it! Let's translate your bathtub recipe into the exact symbols college textbooks use.

Start with our Master Recipe:

$$\text{New Stock} - \text{Old Stock} = (\text{Inflow} - \text{Outflow}) \times dt$$

Divide both sides by $dt$:

$$\frac{\text{Change in Stock}}{dt} = \text{Inflow} - \text{Outflow}$$

Now imagine shrinking $dt$ smaller and smaller—from $1\text{ minute}$, to $1\text{ second}$, to $0.000001\text{ seconds}$, all the way down toward zero.

### Translation 1: The Derivative (Rate of Change)
When $dt$ becomes unimaginably tiny, mathematicians write $\frac{\text{Change in Stock}}{dt}$ as **$\dfrac{dS}{dt}$** and call it the **derivative** of the stock. That turns our bathtub rule into a **differential equation**:

$$\frac{dS}{dt} = \text{Inflow} - \text{Outflow}$$

Don't let the fancy name scare you! All $\frac{dS}{dt} = \text{Inflow} - \text{Outflow}$ says in plain English is:
> **"How fast the bathtub level is changing right now equals Faucet minus Drain."**

### Translation 2: The Integral (Accumulating Tiny Slices)
Now run the movie in reverse! Suppose you know the flows at every moment and want to find the stock at time $t$. With Euler's method, you add up all the tiny rectangular slices $(\text{Inflow} - \text{Outflow}) \times dt$ one after another.

When those slices become infinitely thin, mathematicians replace "add up all the little rectangles" with a tall, stretched-out letter **S** (literally standing for **Sum**!): **$\int$**, called the **integral** sign!

$$S(t) = S(0) + \int_{0}^{t} (\text{Inflow} - \text{Outflow})\,dt$$

In plain English, that terrifying-looking college equation simply says:
> **"The water in the tub right now equals the water you started with, plus all the tiny drops added minus all the tiny drops drained!"**

```mermaid
flowchart LR
    A["Bathtub Intuition (Module 02)"] --> B["Euler Recipe: New = Old + (In - Out) x dt"]
    B -->|"Shrink dt toward 0 (Rate)"| C["Differential Equation: dS/dt = In - Out"]
    B -->|"Shrink dt toward 0 (Total)"| D["Integral: S(t) = S(0) + Sum of (In - Out) dt"]
```

Look how shrinking $dt$ turns Euler's chunky stair-steps into the exact smooth calculus curve for our cooling hot cocoa (from $t = 0$ to $t = 5$ minutes):

```mermaid
xychart-beta
    title "Hot Cocoa Cooling: Exact Calculus (Upper) vs Euler dt=1 (Lower)"
    x-axis "Minutes" [0, 1, 2, 3, 4, 5]
    y-axis "Temperature (C)" 35 --> 85
    line [80.0, 69.1, 60.2, 52.9, 47.0, 42.1]
    line [80.0, 68.0, 58.4, 50.7, 44.6, 39.7]
```
*(Upper curve: Exact Calculus $[80.0, 69.1, 60.2, 52.9, 47.0, 42.1]^\circ\text{C}$. Lower curve: Euler $dt=1\text{ min}$ $[80.0, 68.0, 58.4, 50.7, 44.6, 39.7]^\circ\text{C}$.)*

Whenever someone mentions "differential equations" or "integrals" in high school or college, smile to yourself—you already know they are just talking about **faucets, drains, and bathtubs**!

---

## 5. The Time Step (`dt`) Pitfall — And a Smarter Trick Called RK4

If Euler's recipe is so simple, why don't we save calculation work by picking a giant time step like $dt = 8\text{ minutes}$? Let's test what happens!

> **Pause & Predict #2:** Take our exact same $80^\circ\text{C}$ mug of hot cocoa in a $20^\circ\text{C}$ room (with cooling time constant $\tau = 5\text{ min}$). Suppose an impatient programmer picks **$dt = 8\text{ minutes}$** (bigger than $\tau = 5$!). Compute just the **first step** ($t = 0 \to 8\text{ min}$) using $\text{Outflow} = (80 - 20)/5 = 12^\circ\text{C/min}$. What temperature does the simulator say the cocoa reaches at Minute 8?!
>
> <details>
> <summary>Check your prediction</summary>
>
> **$-16^\circ\text{C}$ — SOLID ICE!**
> Let's check the arithmetic:
> - Step 1 ($t = 0 \to 8$): $\text{Net Change} = -12 \times 8 = -96^\circ\text{C}$. So $\text{New Temp} = 80 - 96 = \mathbf{-16^\circ\text{C}}$!
> - Even worse, watch Step 2 ($t = 8 \to 16$): Now the "cocoa" is $-16^\circ\text{C}$, which is $36^\circ\text{C}$ *below* the $20^\circ\text{C}$ room! So $\text{Outflow} = (-16 - 20)/5 = -7.2^\circ\text{C/min}$ (heat flows *in*), and $\text{Net Change} = +7.2 \times 8 = +57.6^\circ\text{C}$, launching the mug back up to **$-16 + 57.6 = +41.6^\circ\text{C}$**!
> - Step 3 ($t = 16 \to 24$): Drops again to **$+7.04^\circ\text{C}$**!
>
> A mug of hot cocoa in a warm room just turned into an oscillating ice-cube-and-lava machine—purely because $dt$ was too big!
>
> </details>

That disaster is called **numerical integration error** (or **Euler instability**). When $dt$ is bigger than the system's time constant, the simulator keeps slamming on the gas or brakes long after the target has passed, creating **fake wobbles** or impossible **negative stocks** (like $-16^\circ\text{C}$ cocoa or $-5$ rabbits)!

### Two Golden Rules for Picking `dt`
1. **The Quarter-to-Eighth Rule:** Pick $dt$ to be at most **$1/4$ to $1/8$ of the smallest time constant** in your model. For our hot cocoa ($\tau = 5\text{ min}$), $5 / 4 = 1.25\text{ min}$ and $5 / 8 = 0.625\text{ min}$, so choosing $dt = 0.5\text{ min}$ or $dt = 0.25\text{ min}$ keeps things super smooth and accurate!
2. **The Halving Test:** Not sure if $dt$ is small enough? Run your model once, then **cut $dt$ in half** and run it again. If the two graphs look practically identical on top of each other, your $dt$ is safe. If the graph visibly shifts or stops wobbling, cut $dt$ in half again!

> **Pause & Predict #3:** Suppose you build a home-heating model with two balancing loops: a fast hot-cocoa mug cooling on the counter ($\tau = 4\text{ min}$) and a slow living room warming up from a radiator ($\tau = 60\text{ min}$). Which time constant decides how small $dt$ needs to be, and what is a good safe value for $dt$?
>
> <details>
> <summary>Check your prediction</summary>
>
> **The SMALLEST time constant ($\tau = 4\text{ min}$)!** Even if the living room changes slowly, choosing $dt = 5\text{ min}$ would make the cocoa mug explode into fake wobbles. Using the Quarter-to-Eighth Rule on $\tau = 4\text{ min}$ gives $dt \le 1.0\text{ min}$—and picking **$dt = 0.5\text{ min}$** (one-eighth of 4 min) keeps *both* loops super accurate!
>
> </details>

### A Peek at a Smarter Method: Runge-Kutta (RK4)

Euler's method has one tiny flaw: it only looks at the slope (the flow rate) at the **very start** of the step, then walks straight ahead blindfolded until the step ends. That's why it slightly undershoots curving reinforcing loops and slightly overshoots curving balancing loops.

To get much higher accuracy without needing microscopic time steps, scientists and simulators often use **Runge-Kutta 4th Order**—nicknamed **RK4**. Think of RK4 as **"peeking ahead mid-step."** Before committing to a move, RK4 takes four quick trial measurements: one slope at the start of the step, two smarter slopes partway through the middle of the step, and one slope at the predicted end—then blends them into a weighted average! You don't need to memorize the RK4 formula today; just know that whenever you run the Rabbits & Foxes or SIR Epidemic tabs in our [Interactive Lab](./lab.html), RK4 is quietly peeking ahead every frame so populations stay silky-smooth and physically realistic.

---

## 6. How Real Software Runs Your Models Under the Hood

Whether you use professional System Dynamics tools like **Vensim**, **Stella**, or **Insight Maker**, or write your own simulation in **Python** or **JavaScript**, every single one of them runs the exact same clock loop you just calculated by hand!

Look how short our entire hot cocoa simulation is in plain Python—only 8 lines of code:

```python
temp = 80.0          # Initial Stock (degrees C)
room_temp = 20.0     # Goal (degrees C)
tau = 5.0            # Time Constant (minutes)
dt = 1.0             # Time Step (minutes)

for step in range(5):
    outflow = (temp - room_temp) / tau       # Compute flow
    temp = temp + (0 - outflow) * dt         # Master Euler Recipe!
    print(f"Minute {step + 1}: {temp:.4f} C")
```

Run that mentally for `step = 0` (`temp = 80.0`):
- `outflow = (80 - 20) / 5 = 12.0`
- `temp = 80.0 + (0 - 12.0) * 1.0 = 68.0` -> prints `Minute 1: 68.0000 C`!

There is zero hidden wizardry inside a simulator. Every time you drag a slider in **Tab 5 ("Peek Inside the Math")** of the [Interactive Lab](./lab.html), you can watch this exact Euler table calculate live—and even crank `dt` up to `3.5` to watch the hot cocoa turn into a bouncing popsicle right on your screen!

---

> ### Common Trap to Watch Out For: Fake Wobbles vs. Real Wobbles!
>
> When Ryan sees an oscillating (wobbly) graph in a simulation, it is tempting to shout, *"Aha! A balancing loop with a physical delay!"* **Hold on!** Not every wobble comes from the real world. Sometimes a wobble is pure **numerical error** caused by choosing `dt` too large!
>
> **How to tell the difference in 5 seconds:** Cut `dt` in half!
> - If the wobble **shrinks or disappears**, it was a *fake math glitch*—keep shrinking `dt`!
> - If the wobble **stays the exact same shape and rhythm**, it is a *real system behavior* built into your feedback loops and delays!

---

## 3-Bullet Recap

- **One Master Recipe Runs Everything:** Euler Integration updates any stock one slice of time at a time using $\text{New Stock} = \text{Old Stock} + (\text{Inflow} - \text{Outflow}) \times dt$.
- **Bathtubs Are Calculus in Disguise:** Shrinking $dt$ toward zero turns Euler's recipe straight into a differential equation ($\frac{dS}{dt} = \text{Inflow} - \text{Outflow}$) and an integral ($S(t) = S(0) + \int_0^t (\text{Inflow} - \text{Outflow})\,dt$).
- **Respect `dt`:** Picking `dt` too big creates fake wobbles and impossible negative stocks; keep `dt` at or below $1/4$ to $1/8$ of the shortest time constant, verify with the Halving Test, or use RK4 ("peeking ahead mid-step").

---

**Up Next:** Now that you know how the math engine works under the hood, how do real System Dynamics modelers go from a messy real-world headache to a trustworthy simulator? In **[Module 10: How to Build & Test Your Own Models](./10-how-to-build-and-test-models.md)**, you will walk step-by-step through MIT professor John Sterman's 5-step modeling playbook—and solve a chaotic school cafeteria lunch-line crisis!

> **Navigation:** [← Module 08: Famous Real-World Models](./08-famous-real-world-models.md) | [Course Map](./README.md) | [Interactive Lab](./lab.html) | [Module 10: How to Build & Test Models →](./10-how-to-build-and-test-models.md)
