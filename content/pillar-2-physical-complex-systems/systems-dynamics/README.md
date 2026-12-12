# Complete Systems Dynamics for Ryan

Welcome, Ryan!

Ever wondered why a 15-second video can explode to 10 million views overnight, why adding a brand-new highway lane somehow leads to the *exact same* traffic jam a few years later, why an unfamiliar hotel shower swings between freezing and scalding, or why your phone battery can still drain *while it's plugged in*?

Those aren't random glitches in the universe. They are all powered by the same hidden machinery—and learning **System Dynamics** gives you X-ray vision to see how that machinery works.

This course covers the **entire** discipline of System Dynamics—from bathtubs and feedback loops all the way to famous MIT models, the secret intuition behind college calculus, and Donella Meadows' 12 Leverage Points for changing the world—written cleanly, visually, and **without overwhelm**.

---

## How to Read Without Getting Overwhelmed

System Dynamics is deep, so the secret to mastering all of it is **not** speed-reading. Treat this course like leveling up in a great game:

1. **One module per sitting (10–15 minutes).** Each module introduces just one core superpower and connects directly to the one before it. Let an idea bounce around in your head for a day—you'll start spotting it in real life at school, in games, and on the news.
2. **Actually pause at every "Pause & Predict" box.** Before you click to reveal the answer, lock in your own guess. Even when your guess is wrong, *surprising your brain* is the fastest way to permanently wire a concept.
3. **Play with the numbers in the Interactive Lab.** Reading about a bathtub or an epidemic is helpful; dragging a slider in [lab.html](./lab.html) and watching the curves bend in real time makes it unforgettable.
4. **Ignore fancy words until you see the picture.** Every time a technical term shows up (like *endogenous*, *dynamic equilibrium*, or *hysteresis*), you'll get a plain-English story first. Remember the picture (a bathtub, a snowball, a thermostat, a hotel shower), and the vocabulary sticks effortlessly.
5. **Keep Module 12 handy as your Field Guide.** If you ever forget a diagram symbol or want a 10-second refresher, jump to the [Master Cheat Sheet & Visual Glossary](./12-master-cheat-sheet-and-quiz.md).

---

## Complete Course Roadmap

The course is organized into **4 Acts** (12 modules total) plus your **Interactive Playground**.

### Act 1: The Building Blocks (How Systems Are Wired)

| Module | Title | Core Question You'll Master | Est. Time |
| :--- | :--- | :--- | :---: |
| **01** | [What Is a System & Why Systems Dynamics?](./01-what-is-a-system.md) | Why does fixing one obvious piece often backfire—and how do you look beneath the surface? | 12 min |
| **02** | [Stocks and Flows: The Bathtub Principle](./02-stocks-and-flows.md) | Why do even MIT grad students misread simple bathtub graphs? | 14 min |
| **03** | [Feedback Loops: The Engines of Change](./03-feedback-loops.md) | How do just two loop types—Snowballs (`R`) and Thermostats (`B`)—drive everything? | 15 min |

### Act 2: How Systems Move & Surprise Us

| Module | Title | Core Question You'll Master | Est. Time |
| :--- | :--- | :--- | :---: |
| **04** | [Time Delays: The Secret Cause of Wobbles](./04-time-delays.md) | Why do delays turn calm goal-seekers into wild roller coasters? | 13 min |
| **05** | [The 6 Fundamental Modes of Behavior](./05-behavior-modes.md) | How can you read a graph like a detective and spot the hidden loops underneath? | 14 min |
| **06** | [Nonlinearity, Tipping Points & Resilience](./06-nonlinearity-and-tipping-points.md) | Why can one tiny extra push trigger a giant, hard-to-reverse jump? | 14 min |

### Act 3: Traps & Famous Real-World Systems

| Module | Title | Core Question You'll Master | Est. Time |
| :--- | :--- | :--- | :---: |
| **07** | [The 9 Classic System Archetypes & Traps](./07-system-archetypes.md) | What are the 9 recurring traps that fool schools, teams, and governments—and how do you escape them? | 18 min |
| **08** | [Famous Real-World Models](./08-famous-real-world-models.md) | How do Supply Chains (Beer Game), Epidemics (SIR), Rabbits & Foxes, Viral Trends, Climate, and Student Energy actually work? | 18 min |

### Act 4: Building, Testing & Changing Systems

| Module | Title | Core Question You'll Master | Est. Time |
| :--- | :--- | :--- | :---: |
| **09** | [The Math Behind the Curtain: From Bathtubs to Calculus](./09-the-math-behind-the-curtain.md) | How does one tiny arithmetic recipe (`New = Old + Net × dt`) unlock college calculus and computer simulation? | 15 min |
| **10** | [How to Build & Test Your Own Models](./10-how-to-build-and-test-models.md) | What is the 5-step process modelers use to turn a messy real-world puzzle into a trustworthy simulator? | 15 min |
| **11** | [Donella Meadows' 12 Leverage Points](./11-leverage-points.md) | Where should you push a system to get a massive change with minimal effort? | 15 min |
| **12** | [Master Cheat Sheet, Visual Glossary & Mastery Quiz](./12-master-cheat-sheet-and-quiz.md) | Ready for the 12-question Mastery Challenge and your one-stop reference sheet? | 15 min |

### Hands-On Interactive Playground

Open **[Interactive Systems Dynamics Playground (lab.html)](./lab.html)** in your browser anytime! Each tab pairs directly with the modules you're reading:

| Lab Tab | What You Can Play With | Best Paired With |
| :--- | :--- | :--- |
| **Tab 1: Bathtub Lab** | Animated faucet & drain, gravity drain, and the MIT **Pulse Test** | Module 02 |
| **Tab 2: Loops & The Scalding Shower** | Snowball growth, Thermostat goal-seeking, and the Delayed Hotel Shower | Modules 03 & 04 |
| **Tab 3: Ecosystems & Collapse** | S-Curves, Overshoot & Collapse, and Rabbits vs. Foxes predator-prey cycles | Modules 05, 06 & 08 |
| **Tab 4: Viral Spread & Epidemics** | SIR Epidemic Simulator ("flatten the curve") and Viral Game Diffusion | Modules 07 & 08 |
| **Tab 5: Peek Inside the Math** | Euler step-by-step table vs. Exact Calculus curve with adjustable `dt` | Modules 09 & 10 |
| **Tab 6: Archetype & Leverage Detective** | 8 real-world scenario puzzles with instant explanations and score tracker | Modules 07, 11 & 12 |

---

## System Dynamics Visual Symbol Key

You'll see two kinds of diagrams throughout this course: **Stock-and-Flow Diagrams** (showing the plumbing of what builds up and drains down) and **Causal Loop Diagrams** (showing the cause-and-effect circles). Here is your quick decoder ring:

| Symbol / Label | Name | Plain-English Meaning | Everyday Example |
| :---: | :--- | :--- | :--- |
| **`[ Box ]`** | **Stock** | Stuff that builds up or drains down—a snapshot if you hit PAUSE right now | Water in a tub, phone battery `%`, savings balance |
| **`==> Valve ==>`** | **Flow** | A rate over time—the pipe that fills (`Inflow`) or empties (`Outflow`) a stock | Liters/min from faucet, dollars/week earned |
| **`( Cloud )`** | **Source / Sink** | Outside our system boundary (we don't need to track where it came from or goes) | City water main, sewer drain |
| **`( Helper )`** | **Converter / Auxiliary** | A constant, goal, or helper calculation that influences a flow | Target room temperature, screen brightness |
| **`--->`** | **Information Connector** | Sends information or influence (does *not* physically move stuff) | Your eyes reading the water level |
| **`+` or `S`** | **Same Polarity** | Cause and effect move in the **same** direction (up -> up; down -> down) | More practice -> higher skill |
| **`-` or `O`** | **Opposite Polarity** | Cause and effect move in **opposite** directions (up -> down; down -> up) | More lag -> lower enjoyment |
| **`(R)`** | **Reinforcing Loop** | A snowball amplifier (**even** count of `-` links: 0, 2, 4...) | Viral sharing, compound interest |
| **`(B)`** | **Balancing Loop** | A goal-seeking thermostat (**odd** count of `-` links: 1, 3, 5...) | Home heater, filling a glass |
| **`||`** | **Time Delay** | A noticeable lag between a cause happening and its effect showing up | Hot water traveling through shower pipes |

Here is how those symbols look together in a single glance:

```mermaid
flowchart LR
    Source(["Cloud: Source"]) ==> Inflow{{"Flow: Inflow (stuff/time)"}}
    Inflow ==> Stock["Stock: Accumulation (stuff)"]
    Stock ==> Outflow{{"Flow: Outflow (stuff/time)"}}
    Outflow ==> Sink(["Cloud: Sink"])
    Goal("Converter: Goal") -->|"(+) Same"| Gap("Converter: Gap")
    Stock -->|"(-) Opposite"| Gap
    Gap -->|"(+) Info Connector"| Inflow
```

Don't worry if that diagram feels brand new right now—by the end of **Act 1** (just three short modules away), you'll be able to read and draw diagrams like this in your sleep.

---

## Ready to Begin?

Jump straight into **[Module 01: What Is a System & Why Systems Dynamics?](./01-what-is-a-system.md)** ->
