# Module 10: How to Build & Test Your Own Models

> **Navigation:** [← Module 09: The Math Behind the Curtain](./09-the-math-behind-the-curtain.md) | [Course Map](./README.md) | [Interactive Lab](./lab.html) | [Module 11: Donella Meadows' 12 Leverage Points →](./11-leverage-points.md)
>
> **Estimated Read Time:** ~15 minutes

> **Big Idea in One Sentence:** Great modelers never try to copy the entire universe—they follow a disciplined 5-step loop (define one sharp problem, map a feedback hypothesis, write unit-checked equations, try hard to *break* the model with tests, and test policies safely in simulation before touching real life).

---

## Why NASA Crashes Rocket Simulators on Purpose

When NASA designs a Mars rover, they do not build one billion-dollar spacecraft, blast it into space, and cross their fingers on landing day. First, they build a **flight simulator**—and then engineers spend months trying to **break** it! They blast it with hurricane-speed dust storms, zero-gravity glitches, broken thrusters, and impossible sensor readings to find every hidden weakness *before* anyone spends real money or risks a real mission.

A System Dynamics model is a **flight simulator for real-world problems**.

MIT professor **John Sterman** (in his classic textbook *Business Dynamics*) organized the entire craft of building trustworthy models into a **5-Step Modeling Process**. Notice one super important thing right away: it is an **iterative loop**, not a straight one-way street! Whenever testing reveals a surprise, you loop back and sharpen your thinking.

```mermaid
flowchart TD
    S1["Step 1: Problem Articulation (Define Problem, Horizon, Reference Mode, Boundary)"] --> S2["Step 2: Dynamic Hypothesis (CLD and Stock-and-Flow Map)"]
    S2 --> S3["Step 3: Simulation Model (Equations, Parameters, Units Check)"]
    S3 --> S4["Step 4: Testing and Validation (Try to Break the Model)"]
    S4 --> S5["Step 5: Policy Design and Evaluation (Safe What-If Experiments)"]
    S4 -->|"Flaw found? Refine structure or equations"| S2
    S4 -->|"Missing feedback loop? Expand boundary"| S1
    S5 -->|"Side effect found? Redesign policy"| S4
```

To make all 5 steps feel concrete and hands-on, let's build a real model together right now—solving a chaotic problem every middle schooler knows by heart:

> **Ryan's Modeling Mission:** *"Why does our school cafeteria lunch line explode to 50+ kids right after the 12:00 PM bell, leaving half the students with barely 10 minutes to eat—and how can we fix it without blowing the school's budget?"*

---

## Step 1: Problem Articulation — "Model a Problem, Not a System!"

The #1 rookie mistake in modeling is saying, *"I'm going to model my entire school!"* That is impossible—there are millions of tiny details from locker combinations to gym shoe colors.

Sterman's golden rule is: **Always model a specific *problem*, never an entire *system*.**

To lock down Step 1 cleanly, answer three quick questions:

### 1. What is our Time Horizon?
Pick a clock window long enough to see the problem build up *and* play out. For the cafeteria surge, **30 minutes** (12:00 PM to 12:30 PM) is perfect—long enough to capture the rush and watch the line drain, without getting lost in months of school calendars.

### 2. What is our Reference Mode?
A **Reference Mode** is a quick Behavior-Over-Time Graph (BOTG) showing *what is actually happening now* (the feared pattern) versus *what we hope happens* (the desired pattern).

```mermaid
xychart-beta
    title "Reference Mode: Current 1-Bell Surge (Upper) vs Desired Smooth Line (Lower)"
    x-axis "Minutes After 12:00 Bell" [0, 2, 4, 5, 6, 8, 10, 12, 14]
    y-axis "Students Waiting in Line" 0 --> 65
    line [0, 20, 40, 50, 44, 32, 20, 8, 2]
    line [0, 10, 14, 15, 14, 12, 10, 5, 2]
```
*(Upper curve: Current 1-bell lunch spike peaking around 50 students at 12:05 PM. Lower curve: Hoped-for smooth, manageable line.)*

### 3. Where is the System Boundary? (Endogenous vs. Exogenous vs. Excluded)
Every model needs a crisp **Boundary Chart** sorting variables into three buckets:
- **Endogenous (Inside):** Variables generated *inside* our feedback loops—the model calculates them every tick.
- **Exogenous (Outside Inputs):** Given settings or schedules fed in from outside that affect the system, but aren't changed by it during our 30-minute window.
- **Excluded (Left Out on Purpose):** Real-world details that do not matter for this specific lunch-line spike.

| Endogenous (Inside Feedback Loops) | Exogenous (Given Outside Inputs) | Excluded (Left Out on Purpose) |
| :--- | :--- | :--- |
| Students Waiting in Line (Stock) | Bell Release Schedule (arrival rush) | Classroom wall colors |
| Serving Rate (students/min) | Number of Open Cash Registers | Friday's dessert menu |
| Estimated Wait Time (minutes) | Baseline Cashier Speed | School bus routes |
| Students Giving Up / Balking Rate | Total Lunch Period Length (30 min) | Student homework grades |
| Cashier Rush Pressure & Fumbles | | Weather outside |

> **Pause & Predict #1:** Look at that Boundary Chart. Why did we put **Bell Release Schedule** in the *Exogenous* column instead of *Endogenous*, and why did we put **Classroom Wall Colors** in *Excluded*?
>
> <details>
> <summary>Check your prediction</summary>
>
> - **Bell Release Schedule** is *Exogenous* because it strongly drives the lunch rush (when the bell rings, kids flood into the cafeteria), **but** the length of the lunch line doesn't cause the school bell to ring differently during that 30-minute lunch period—so it is a one-way outside input.
> - **Classroom Wall Colors** is *Excluded* because changing blue walls to green walls has zero meaningful effect on how fast kids move through a cafeteria register! Leaving irrelevant clutter out keeps the model clear and honest.
>
> </details>

---

## Step 2: Formulating a Dynamic Hypothesis

A **Dynamic Hypothesis** is your best working theory of *how the feedback loops inside the system create the Reference Mode*. Remember the endogenous perspective from Module 01: we look for the structure *inside* the cafeteria!

### Part A: Draw the Causal Loop Diagram (CLD)
Let's trace three real loops inside our cafeteria and verify every single polarity (`+` = same direction, `-` = opposite direction) and loop type (even minuses = **Reinforcing `R`**, odd minuses = **Balancing `B`**):

1. **Loop `B1` — Checkout Clearing (Balancing):** More `Students in Line` increases `Serving Rate` (up to register capacity: `+`), and a higher `Serving Rate` drains `Students in Line` (`-`). **1 minus sign (odd) = `B1`**.
2. **Loop `B2` — "Forget It, I'll Sit Down" / Balking (Balancing):** More `Students in Line` increases `Estimated Wait Time` (`+`), which increases `Students Leaving Line` (`+`), which lowers `Students in Line` (`-`). **1 minus sign (odd) = `B2`**.
3. **Loop `R1` — Cashier Rush & Fumbles (Reinforcing):** More `Students in Line` raises `Cashier Rush Pressure` (`+`), which causes more `Tray and Payment Fumbles` (`+`), which *slows down* `Serving Rate` (`-`), leaving *even more* `Students in Line` (`-`). **2 minus signs (even) = `R1`**—a sneaky vicious cycle!

```mermaid
flowchart LR
    Line["Students in Line (Stock)"] -->|"(+)"| Serve["Serving Rate"]
    Serve -->|"(-)"| Line
    Line -->|"(+)"| Wait["Estimated Wait Time"]
    Wait -->|"(+)"| Balk["Students Leaving Line"]
    Balk -->|"(-)"| Line
    Line -->|"(+)"| Rush["Cashier Rush Pressure"]
    Rush -->|"(+)"| Fumble["Tray and Payment Fumbles"]
    Fumble -->|"(-)"| Serve
    B1(("B1: Checkout"))
    B2(("B2: Balking"))
    R1(("R1: Rush Snowball"))
```

### Part B: Convert to a Stock-and-Flow Map
CLDs are great for spotting loops, but to simulate numbers we need a **Stock-and-Flow Map** showing our bathtub (`Students in Line`), its faucet (`Arrival Rate`), and its drains (`Serving Rate` and `Balking Rate`):

```mermaid
flowchart LR
    C1(("Cloud: Hallways")) ==> Arr("Inflow: Arrival Rate (students/min)")
    Arr ==> S["Students in Line (Stock: students)"]
    S ==> Srv("Outflow: Serving Rate (students/min)")
    Srv ==> C2(("Cloud: Dining Tables"))
    S ==> Blk("Outflow: Balking Rate (students/min)")
    Blk ==> C3(("Cloud: Gave Up"))
    Reg("Open Registers (registers)") --> Srv
    Speed("Cashier Speed (students/reg/min)") --> Srv
    S -.->|"limits max checkout"| Srv
    S -.->|"drives wait time"| Blk
```

---

## Step 3: Formulating the Simulation Model (Equations & Units Check!)

Now we turn our Stock-and-Flow map into simple, testable math—starting with the clean core version (before adding fumbles or balking, so we can check the baseline math cleanly!).

### Core Cafeteria Equations
- **Stock:** $\text{Students in Line}$ (units: `students`), Initial Value $= 0\text{ students}$ at 12:00 PM ($t = 0$).
- **Inflow (`Arrival Rate`):** When the 12:00 PM bell rings for all grades at once, **18 students/min** stream into line during the first 5 minutes ($t = 0$ to $5$, totaling 90 rush students), then a steady trickle of **2 students/min** after $t = 5$.
- **Parameters:** `Open Registers` $= 2\text{ registers}$; `Cashier Speed` $= 4\text{ students / (register} \cdot \text{min)}$.
- **Max Checkout Capacity:** $2 \times 4 = 8\text{ students/min}$.
- **Outflow (`Serving Rate`):** You can never check out more kids than are actually standing in line! So:
  $$\text{Serving Rate} = \min\!\left(8,\; \frac{\text{Students in Line}}{dt}\right)$$

### Strict Dimensional Consistency (The Units Check!)
In System Dynamics, **every equation's units MUST match on both sides like balanced fractions**, with zero made-up "fudge numbers." Check our capacity equation:

$$\text{Max Capacity} = 2\;\text{registers} \times 4\;\frac{\text{students}}{\text{register} \cdot \text{minute}} = 8\;\frac{\text{students}}{\text{minute}}$$

Notice how `registers` cancels out cleanly, leaving `students / minute`—the exact units of a flow!

And check our Euler stock update equation from Module 09:

$$\text{New Line}\;[\text{students}] = \text{Old Line}\;[\text{students}] + (\text{Arrival} - \text{Serving})\;\left[\frac{\text{students}}{\text{min}}\right] \times dt\;[\text{min}]$$

The `min` units cancel out, leaving `students + students = students`. **100% dimensionally consistent!** (If someone accidentally wrote `New Line = Old Line + Serving Rate`, they would be adding `students` + `students/min`—like adding apples to miles per hour! Immediate unit-check catch!)

### Baseline Simulation Table ($dt = 1\text{ minute}$)
Let's run our baseline cafeteria model step by step using Euler Integration (`New = Old + (Inflow - Outflow) × dt`):

| Time Step | Old Line (students) | Arrival Inflow (students/min) | Serving Outflow $= \min(8, \text{Old}/1)$ | Net Flow (students/min) | New Line (students) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $t = 0 \to 1$ | $0$ | $18$ | $0$ *(empty at $t=0$)* | $+18$ | **$18$** |
| $t = 1 \to 2$ | $18$ | $18$ | $8$ | $+10$ | **$28$** |
| $t = 2 \to 3$ | $28$ | $18$ | $8$ | $+10$ | **$38$** |
| $t = 3 \to 4$ | $38$ | $18$ | $8$ | $+10$ | **$48$** |
| $t = 4 \to 5$ | $48$ | $18$ | $8$ | $+10$ | **$58$** *(Peak!)* |
| $t = 5 \to 6$ | $58$ | $2$ | $8$ | $-6$ | **$52$** |
| $t = 6 \to 7$ | $52$ | $2$ | $8$ | $-6$ | **$46$** |
| $t = 7 \to 8$ | $46$ | $2$ | $8$ | $-6$ | **$40$** |

At the 12:05 PM peak of **58 students**, a kid joining the back of the line faces **$58 / 8 = 7.25\text{ minutes}$** just standing around waiting (and the backlog doesn't finish clearing until around 12:14 PM!).

---

## Step 4: Testing & Validation — "Try to Break Your Own Model!"

Statistician **George Box** wrote the most famous sentence in all of modeling:

> **"All models are wrong, but some are useful."**

Think about a subway map. Geographically, a subway map is *totally wrong*—the tunnels aren't straight neon lines, and the distances between stations aren't drawn to scale! Yet if you want to get across the city without getting lost, a subway map is **way more useful** than a gigantic, ultra-detailed satellite photo.

Because no model is "100% true," System Dynamics modelers never claim they "proved" a model right. Instead, we **build confidence** by throwing **8 tough stress-tests** at it and trying our hardest to break it!

| # | Validation Test | Plain-English Question | How Ryan Tests the Cafeteria Model |
| :-: | :--- | :--- | :--- |
| **1** | **Boundary Adequacy** | Did we leave out any vital feedback loop needed for our problem? | For a single 30-min lunch, our boundary fits. If we studied an entire *semester*, we'd need to add a loop where frustrated kids start packing lunch from home! |
| **2** | **Structure Assessment** | Does every equation obey physical laws and realistic human behavior? | Cashiers cannot serve negative students, and a student cannot be served before entering the line! |
| **3** | **Dimensional Consistency** | Do units balance on both sides of *every* equation without fudge factors? | Checked above! `registers * (students/register/min) = students/min`, and `flow * dt = students`. |
| **4** | **Parameter Assessment** | Are our numbers grounded in real life, not wild guesses? | Ryan sits in the cafeteria with a stopwatch for 3 days and confirms each cashier averages ~4 kids/min (15 seconds per student). |
| **5** | **Extreme Conditions Test** | If we crank inputs to `0` or `10,000`, does the model still stay sane? | Set `Arrival = 0` -> line stays `0` (never negative!). Set `Open Registers = 0` -> serving is `0` and line grows steadily. Set `Arrival = 500` -> serving caps at `8/min`. |
| **6** | **Integration Error Test** | If we cut `dt` in half, does the graph stay basically the same? | **Look what we catch below!** Halving `dt` from `1.0 -> 0.5 -> 0.25 -> 0.05` shrinks the artificial startup lag at $t = 0$ and reveals the true peak of **50 students**! |
| **7** | **Behavior Reproduction** | Does the simulation recreate our Reference Mode *for the right reasons*? | Yes! Line shoots up rapidly during the 5-min bell rush, peaks right at 12:05 PM, and drains slowly over the next ~8–9 minutes—just like Ryan observed! |
| **8** | **Sensitivity Analysis** | If an uncertain parameter shifts, how much does our answer change? | Check all **3 levels** below: Numerical, Behavioral, and Policy sensitivity! |

### Zoom-In A: Look What the Integration Error Test Just Caught!
Remember our baseline table with $dt = 1\text{ min}$ gave a peak of **58 students**? Why? Look closely at the very first row ($t = 0 \to 1$): because the line started at `0` at 12:00:00, Euler froze `Serving Outflow = 0` for the *entire* first minute, even though kids arrived seconds after the bell! Watch what happens when we run the **Integration Error Test** (halving `dt` repeatedly):

| Time Step ($dt$) | Baseline Peak (2 reg, 1 bell) | Policy B Peak (3 reg, 1 bell) | Policy C Peak (2 reg, staggered bells) |
| :--- | :---: | :---: | :---: |
| $dt = 1.00\text{ min}$ | $58.0$ students | $42.0$ students | $18.0$ students |
| $dt = 0.50\text{ min}$ | $54.0$ students | $36.0$ students | $14.0$ students |
| $dt = 0.25\text{ min}$ | $52.0$ students | $33.0$ students | $12.0$ students |
| $dt = 0.05\text{ min}$ | $50.4$ students | $30.6$ students | $10.4$ students |
| **True Continuous ($dt \to 0$)** | **$50.0$ students** | **$30.0$ students** | **$10.0$ students** |

Aha!! Halving `dt` immediately caught an 8-student startup artifact—and showed us the exact continuous peaks (`50` vs. `30` vs. `10`)! That is why **Test #6 (Integration Error)** is non-negotiable!

> **Pause & Predict #2 (Extreme Conditions Test!):** Suppose a classmate skips the `min(...)` check and writes a lazy equation: `Serving Rate = 8 students/min` (always 8, no matter what!). Now run the **Extreme Conditions Test**: suppose a snow day cancels school so `Arrival Rate = 0 students/min` and `Initial Line = 0`. What crazy number does that lazy model report after 5 minutes?
>
> <details>
> <summary>Check your prediction</summary>
>
> **$-40$ students standing in line!**
> Each minute, the equation subtracts 8 students from an empty cafeteria ($0 - 8 \times 5 = -40$). Extreme Conditions Tests are like superpowers—plugging in zero immediately catches unrealistic equations that might have stayed hidden on a normal busy day!
>
> </details>

### Zoom-In B: The 3 Levels of Sensitivity Analysis
When you tweak a parameter (like guessing Cashier Speed might actually be `3.5` or `4.5` students/min instead of `4.0`), three very different kinds of sensitivity can happen:

1. **Numerical Sensitivity (Usually Fine):** Changing a parameter shifts the exact number slightly (e.g., peak line moves from 50 students to 55 students). Almost *every* real model has numerical sensitivity—don't panic!
2. **Behavioral Sensitivity (Pay Close Attention!):** Changing a parameter flips the *entire shape* of the graph (for example, if Cashier Speed drops so low that the rush loop `R1` takes over, turning a draining bump into an exploding line that never clears before lunch ends!).
3. **Policy Sensitivity (The Most Important Check!):** Changing an uncertain parameter flips **which solution wins**! If Policy C beats Policy B when cashiers are fast, *and* still beats Policy B when cashiers are slow, then Policy C is a **robust policy** you can pitch to the principal with confidence!

---

## Step 5: Policy Design & Evaluation (Safe "What-If" Experiments!)

Now comes the payoff! Instead of arguing in a hallway or spending thousands of school dollars blindly, Ryan tests **three candidate policies** safely inside the simulator:

1. **Policy A: Tell Cashiers "Work Faster!"**
   - *Simulator Prediction:* Pushing staff past their sustainable speed triggers **Loop `R1` (Cashier Rush & Fumbles)**—more dropped trays, pin-pad errors, and tired cashiers. The fix fights back! That's classic **policy resistance**.
2. **Policy B: Buy & Staff a 3rd Cash Register** (capacity jumps from `8` to `12 students/min`)
   - *Simulator Prediction:* Expensive (new hardware + extra daily worker), cuts continuous peak from **50 down to 30 students** (peak wait drops from $6.25\text{ min}$ to $30/12 = 2.50\text{ min}$).
3. **Policy C: Stagger the Lunch Bell by 5 Minutes!** (Release half the classes at 12:00 PM and the other half at 12:05 PM -> same 90 rush students, now arriving at **9 students/min for 10 minutes** instead of 18/min for 5 minutes!)
   - *Simulator Prediction:* Costs **zero dollars**, keeps just 2 registers, and slashes the continuous peak from **50 down to just 10 students** (peak wait drops from $6.25\text{ min}$ to $10/8 = \mathbf{1.25\text{ min}}$—an **80% reduction** in peak line length!).

Look at Policy C's exact step-by-step numbers even at $dt = 1\text{ min}$ (compare directly against our Baseline table!):

| Time Step | Baseline Line ($dt=1$, 18/min for 5 min) | Policy B Line ($dt=1$, 3 registers) | Policy C Line ($dt=1$, Staggered 9/min for 10 min) |
| :--- | :---: | :---: | :---: |
| $t = 1\text{ min}$ | $18$ | $18$ | $9$ |
| $t = 3\text{ min}$ | $38$ | $30$ | $11$ |
| $t = 5\text{ min}$ | **$58$ *(Peak)*** | **$42$ *(Peak)*** | $13$ |
| $t = 8\text{ min}$ | $40$ | $12$ | $16$ |
| $t = 10\text{ min}$ | $28$ | $2$ | **$18$ *(Peak)*** |
| $t = 12\text{ min}$ | $16$ | $2$ | $6$ |

Before celebrating, a true systems modeler always checks for **unintended side effects** of Policy C:
- *Side effect check:* If half the school walks into the hallway at 12:00 PM while the other half is still in class for 5 minutes, hallway chatter might disturb nearby classrooms! Solution: release classrooms on the *same hallway wing* together, and keep the lunch corridor quiet.

> **Pause & Predict #3:** Suppose Ryan isn't 100% sure whether the cashiers average `4.0 students/min` or only `3.5 students/min` on pizza day. Why should Ryan test **Policy C (Staggered Bells)** against **Policy B (3rd Register)** under *both* speeds before presenting to the principal? What is the official name of this test?
>
> <details>
> <summary>Check your prediction</summary>
>
> This is a **Policy Sensitivity Test** (Part 3 of Sensitivity Analysis)! You want to make sure your winning recommendation doesn't depend on one lucky guess. (Check the math: at `3.5 students/min` per register, 2 registers serve `7/min` -> Baseline continuous peak jumps to `(18 - 7) × 5 = 55`, Policy B with 3 registers serves `10.5/min` -> peak `(18 - 10.5) × 5 = 37.5`, and Policy C staggered at `9/min` -> peak `(9 - 7) × 10 = 20`! Policy C STILL crushes Policy B even on hectic pizza days—making it a truly **robust policy**!)
>
> </details>

---

> ### Common Trap to Watch Out For: The "Kitchen Sink" Trap!
>
> When Ryan starts building a model, it is SO tempting to add everything you can think of—vending machines, pizza calories, locker distance, friend groups—believing that *"more detail = more accurate."*
>
> **Actually, the opposite happens!** Bloated "kitchen sink" models become impossible to debug, impossible to explain, and hide the real feedback loops underneath mountains of guesswork. Start with the **smallest possible model** that reproduces your Reference Mode, pass all 8 validation tests, and only add a new variable if a real question demands it!

---

## 3-Bullet Recap

- **Model a Problem, Not a System:** Sterman's 5-step process (Articulate Problem -> Dynamic Hypothesis -> Simulation Model -> Testing & Validation -> Policy Design) starts with a clear Reference Mode, time horizon, and Endogenous/Exogenous/Excluded boundary.
- **Try Hard to Break Your Model:** *"All models are wrong, but some are useful."* Build confidence with all 8 validation tests—especially Dimensional Consistency, Extreme Conditions (plug in zero!), Integration Error (halve `dt`!), and all 3 levels of Sensitivity Analysis (Numerical, Behavioral, Policy).
- **Test Policies Before Touching Reality:** Simulators let you discover low-cost, high-impact redesigns (like staggering a lunch bell for zero dollars!) while catching policy resistance and side effects before anyone gets burned.

---

**Up Next:** Did you notice something wild about our cafeteria solution? Spending thousands of dollars on a new cash register barely beat a *zero-dollar* tweak to the bell schedule! That wasn't luck—some places to push a system have 10x or 100x more power than others. In **[Module 11: Donella Meadows' 12 Leverage Points](./11-leverage-points.md)**, you will unlock the most famous ranked playbook in all of systems thinking—from the weakest little knobs all the way up to world-changing mindsets!

> **Navigation:** [← Module 09: The Math Behind the Curtain](./09-the-math-behind-the-curtain.md) | [Course Map](./README.md) | [Interactive Lab](./lab.html) | [Module 11: Donella Meadows' 12 Leverage Points →](./11-leverage-points.md)
