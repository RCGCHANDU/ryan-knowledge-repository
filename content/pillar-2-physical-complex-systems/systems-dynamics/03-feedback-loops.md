[<- Prev: Module 02](./02-stocks-and-flows.md) | [Course Home](./README.md) | [Next: Module 04 — Time Delays ->](./04-time-delays.md)

# Module 03: Feedback Loops: The Engines of Change

*Estimated read time: 15 minutes*

> **Big Idea in One Sentence:** Every boom, crash, viral explosion, and rock-steady habit in the universe is powered by just two kinds of closed cause-and-effect engines: **Reinforcing loops** (snowballs) and **Balancing loops** (thermostats).

---

## Two Everyday Magic Tricks: The Viral Clip & The Cozy Room

Imagine two totally different scenes happening in your house on a Saturday afternoon, Ryan:

1. **On your phone:** Someone posts a hilarious 12-second clip of a golden retriever skateboarding. Ten people watch it and share it. Each of them brings in more viewers, who share it even faster. By dinnertime, the video has jumped from 10 views -> 100 -> 1,000 -> 100,000 -> **2 million views**!
2. **In your living room:** Meanwhile, the winter temperature outside drops 20 degrees—yet your living room stays calmly parked right at **70°F** all afternoon. Every time the room dips to 69°F, the heater clicks on; the moment it warms back to 70°F, the heater clicks off.

One scene explodes like a rocket ship. The other calmly guards a target like a goalkeeper.

Amazingly, **those two patterns are the ONLY two types of feedback loops that exist in System Dynamics.** Everything else—predator-prey cycles, traffic jams, epidemics, economic bubbles, and burnout—is built by combining these two engines!

---

## Causal Loop Diagrams (CLDs): Drawing Cause-and-Effect Circles

To map feedback loops quickly, systems thinkers draw a **Causal Loop Diagram (CLD)**. It's simply variables connected by arrows showing *what pushes on what* around a closed circle.

> **Pro Naming Tip:** Always write variable names as **neutral quantities that can go up or down** (like `Practice Hours`, `Room Temp`, or `Active Players`)—never words with built-in directions like *"More Practice"* or *"Falling Grades."* That way, you never confuse yourself trying to imagine *"Falling Grades going down!"*

### Link Polarities: `+` (Same) and `-` (Opposite)

Every arrow in a CLD gets a tiny polarity sign right beside the arrowhead:

- **`+` (also written `S` for Same):** Cause and effect move in the **same direction** (all else equal).
  - If A goes **UP**, B goes **UP** (higher than it otherwise would have been).
  - If A goes **DOWN**, B goes **DOWN** (lower than it otherwise would have been).
  - *Example:* `Practice Hours -->(+) Skill Level` (More practice -> higher skill; less practice -> lower skill).
- **`-` (also written `O` for Opposite):** Cause and effect move in **opposite directions** (all else equal).
  - If A goes **UP**, B goes **DOWN** (lower than it otherwise would have been).
  - If A goes **DOWN**, B goes **UP** (higher than it otherwise would have been).
  - *Example:* `Game Lag -->(-) Player Enjoyment` (More lag -> lower enjoyment; less lag -> higher enjoyment).

*(Why do we say "higher or lower than it otherwise would have been"? Take `Deaths -->(-) Population`. Even during a baby boom when total Population is still rising, more Deaths still pushes Population **lower than it would have been**—so the arrow is strictly `-`!)*

---

## The Secret Shortcut: Counting Minus Signs to Find Loop Polarity

Once arrows form a closed loop, how do you tell whether the whole loop is a **Snowball (`R`)** or a **Thermostat (`B`)**?

You have **two foolproof tools** (always use both to double-check yourself!):

1. **The Minus-Sign Shortcut:** Walk once around the closed loop and count **ONLY the `-` (Opposite)** links:
   - **EVEN number of `-` links (`0, 2, 4, ...`) -> Reinforcing Loop (`R`)!** Just like multiplying negatives in math (`(-1) × (-1) = +1`), two opposite links flip the direction twice and end up reinforcing the original change!
   - **ODD number of `-` links (`1, 3, 5, ...`) -> Balancing Loop (`B`)!** The change comes back around pushing in the *opposite* direction, trying to cancel itself out!
2. **The Story Test ("Walk the Loop"):** Pick one variable and imagine pushing it **UP**. Follow the arrows all the way around once.
   - Does the loop push your starting variable **even higher**? -> **Reinforcing (`R`)**.
   - Does the loop push your starting variable **back down**? -> **Balancing (`B`)**.

### Pause & Predict #1

Use BOTH the **Minus-Sign Shortcut** and the **Story Test** to classify these two loops as **Reinforcing (`R`)** or **Balancing (`B`)**:

**Loop 1 (Filling a Water Glass):**
`Water Level -->(-) Empty Space Left -->(+) Pitcher Tilt -->(+) Water Level`

**Loop 2 (The Midnight Homework-Stress Spiral):**
```mermaid
flowchart LR
    Backlog["Homework Backlog"] -->|"(+) Same"| Stress["Stress Level"]
    Stress -->|"(-) Opposite"| Sleep["Hours of Sleep"]
    Sleep -->|"(+) Same"| Focus["Next-Day Focus"]
    Focus -->|"(-) Opposite"| Backlog
```

<details>
<summary>Check your prediction</summary>

- **Loop 1 -> Balancing (`B`)!**
  - *Minus count:* `1` minus sign (`Water Level -->(-) Empty Space Left`). Odd = `B`!
  - *Story test:* Water Level UP -> Empty Space Left DOWN -> Pitcher Tilt DOWN -> less water pours in, slowing/stopping Water Level's rise. It guides the glass smoothly to full!
- **Loop 2 -> Reinforcing (`R`)!** *(Surprise—even though it has minus signs!)*
  - *Minus count:* `2` minus signs (`Stress -->(-) Sleep` and `Focus -->(-) Backlog`). Even = `R`!
  - *Story test:* Homework Backlog UP -> Stress UP (`+`) -> Sleep DOWN (`-`) -> Next-Day Focus DOWN (`+`, moves same way as Sleep) -> Homework Backlog UP (`-`, less focus means less work finished, so the backlog grows!). A change came back pushing in the **same** direction—a classic vicious spiral!

</details>

---

## Engine #1: Reinforcing Loops (`R`) — Snowballs & Spirals

A **Reinforcing Loop (`R`)** amplifies whatever is already happening. The bigger a stock gets, the faster it grows—like rolling a wet snowball down a snowy hill: bigger snowball -> picks up more snow per roll -> becomes an even bigger snowball!

Here are two classic Reinforcing loops side by side:

```mermaid
flowchart LR
    subgraph Viral ["Loop R1: Viral Video (0 minuses = R)"]
        Viewers["Current Viewers"] -->|"(+) Same"| Shares["Shares per Hour"]
        Shares -->|"(+) Same"| NewViewers["New Viewers"]
        NewViewers -->|"(+) Same"| Viewers
    end

    subgraph Savings ["Loop R2: Compound Interest (0 minuses = R)"]
        Bank["Money in Savings"] -->|"(+) Same"| Interest["Interest Earned per Year"]
        Interest -->|"(+) Same"| Bank
    end
```

### Virtuous vs. Vicious Cycles

Reinforcing loops don't have a "good" or "bad" switch—they blindly amplify whichever way the ball starts rolling:

- **Virtuous Cycle (upward snowball):** More Practice -> Better Basketball Shot -> More Fun & Confidence -> More Practice! Or Money in Savings -> More Interest -> More Money in Savings!
- **Vicious Cycle (downward spiral):** Fewer Players Online -> Longer Matchmaking Wait -> Frustrated Players Quit -> Even Fewer Players Online! Or our Stress-Sleep-Focus loop above!

### Worked Numerical Example #1: Straight-Line vs. Reinforcing Compound Growth

Why do Reinforcing loops shock human intuition? Because they don't grow in a straight line—they curve upward in **Exponential Growth**!

Suppose Ryan puts **1,000.00 dollars** into two imaginary accounts:
- **Account A (No Loop — Linear):** Adds a flat **100.00 dollars** every year, no matter how big the balance is.
- **Account B (Reinforcing Loop `R` — 10% Compound Interest):** Adds **10% of the current balance** every year (`Interest = 0.10 × Starting Balance`).

Watch what happens year by year:

| Year | Account B Start (dollars) | Interest Earned `+10%` (dollars) | Account B End — **Reinforcing `R`** (dollars) | Account A End — **Linear `+100/yr`** (dollars) | Lead of `R` over Linear |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Year 1** | 1,000.00 | +100.00 | **1,100.00** | 1,100.00 | +0.00 |
| **Year 2** | 1,100.00 | +110.00 | **1,210.00** | 1,200.00 | +10.00 |
| **Year 3** | 1,210.00 | +121.00 | **1,331.00** | 1,300.00 | +31.00 |
| **Year 4** | 1,331.00 | +133.10 | **1,464.10** | 1,400.00 | +64.10 |
| **Year 5** | 1,464.10 | +146.41 | **1,610.51** | 1,500.00 | +110.51 |
| *Year 7* | — | *(continuing +10%/yr)* | ***1,948.72*** | *1,700.00* | *+248.72* |
| *Year 10* | — | *(continuing +10%/yr)* | ***2,593.74*** | *2,000.00* | *+593.74* |
| *Year 20* | — | *(continuing +10%/yr)* | ***6,727.50*** | *3,000.00* | ***+3,727.50!*** |

*(Years 1–5 are exact to the penny; Years 7, 10, and 20 are rounded to the nearest cent using `1,000 × 1.10^Year`.)*

Notice two cool things:
1. In Year 1 and Year 2, the Reinforcing loop looks *boring*—barely 10 dollars ahead of the straight line! By Year 20, it's more than **double** the linear account! That's why compounding starts sneaky and ends gigantic.
2. **The Rule of 70 Superpower:** Want to estimate how long any Reinforcing loop takes to **double**? Divide `70` by the growth percentage! At `10%` per year: `70 ÷ 10 = 7 years`—and sure enough, by Year 7 our 1,000 dollars nearly doubled to `1,948.72` dollars!

*(Quick precision note on **decay**: What about a hot cup of cocoa cooling smoothly down toward room temperature, or radioactive atoms steadily shrinking by 10% every year toward zero? Even though people call that "exponential decay," count the minus signs: `Stock -->(+) Outflow -->(-) Stock` has **1 minus sign**—so smooth decay toward zero is actually a **Balancing loop** whose goal is zero! A downward **Reinforcing** loop is a vicious spiral that accelerates away from stability—like snowballing debt or a collapsing game lobby!)*

---

## Engine #2: Balancing Loops (`B`) — Thermostats & Goal-Seekers

If Reinforcing loops are the gas pedal of the universe, **Balancing Loops (`B`)** are the steering wheel and cruise control.

Every Balancing loop is chasing a **Goal** (a target state). At the heart of almost every Balancing loop sits one tiny equation:

$$\text{Gap} = \text{Goal} - \text{Actual}$$

When `Actual` is far from `Goal`, the `Gap` is big, so the loop pushes hard. As `Actual` gets closer to `Goal`, the `Gap` shrinks, so the loop gently eases off—sliding smoothly onto the target!

Look at how your home **Thermostat** works:

```mermaid
flowchart LR
    Goal("Goal Temp: 70 F") -->|"(+) Same"| Gap["Temperature Gap (Goal - Actual)"]
    Actual["Actual Room Temp"] -->|"(-) Opposite"| Gap
    Gap -->|"(+) Same"| Heat["Heater Heat Flow"]
    Heat -->|"(+) Same"| Actual
```

Let's verify the loop (`Actual -> Gap -> Heat -> Actual`):
- `Actual -->(-) Gap`: Higher room temp makes `Goal − Actual` **smaller** (`-`).
- `Gap -->(+) Heat`: Bigger gap makes the heater push **more** heat (`+`).
- `Heat -->(+) Actual`: More heat makes room temp **higher** (`+`).
- Count minus signs inside the closed loop: **1 minus sign (ODD)** -> **Balancing Loop (`B`)!**

Balancing loops keep your entire life running without you even noticing:
- **Filling a water glass:** Goal = rim of the glass; Actual = water level; Gap = empty space left. You pour fast at first, then slow to a trickle right before the top!
- **Your body's blood sugar:** After you eat pizza, blood sugar rises above target -> your pancreas releases insulin (`+`) -> cells absorb sugar (`+`) -> blood sugar drops back toward target (`-`). One minus sign -> **Balancing (`B`)!**

### Worked Numerical Example #2: The Goal-Seeking Thermostat

Suppose your bedroom is chilly at **54.0°F**, and you set the thermostat Goal to **70.0°F**. Suppose every 10 minutes, the heater closes **half (`50%`) of the remaining Gap** (`Heat Added = 0.5 × Gap`):

| 10-Min Step | Starting Temp (`Actual`) | `Gap = 70.0 - Actual` | Heat Added (`0.5 × Gap`) | Ending Room Temp |
| :---: | :---: | :---: | :---: | :---: |
| **Step 1 (0 -> 10 min)** | 54.0°F | 16.0°F | `+8.0°F` | **62.0°F** *(Big jump!)* |
| **Step 2 (10 -> 20 min)** | 62.0°F | 8.0°F | `+4.0°F` | **66.0°F** |
| **Step 3 (20 -> 30 min)** | 66.0°F | 4.0°F | `+2.0°F` | **68.0°F** |
| **Step 4 (30 -> 40 min)** | 68.0°F | 2.0°F | `+1.0°F` | **69.0°F** |
| **Step 5 (40 -> 50 min)** | 69.0°F | 1.0°F | `+0.5°F` | **69.5°F** |
| **Step 6 (50 -> 60 min)** | 69.5°F | 0.5°F | `+0.25°F` | **69.75°F** *(Gliding gently to 70°F!)* |

Look at that pattern: fast progress at first (`+8°F`), then smaller and smaller steps (`+4`, `+2`, `+1`, `+0.5`, `+0.25`) as the room settles smoothly onto `70°F`.

### Pause & Predict #2 (The Open-Window Puzzle!)

Keep that exact same thermostat rule (`Goal = 70.0°F`, heater adds `0.5 × Gap` every 10 minutes)—EXCEPT now someone cracks a window on a freezing night, so the room constantly **loses `2.0°F`** every 10 minutes.

At what exact room temperature will the room reach **Dynamic Equilibrium** (where `Heat Added = Heat Lost`), and will it ever reach 70.0°F?

<details>
<summary>Check your prediction</summary>

The room settles at **66.0°F**—and never quite reaches 70.0°F while the window stays open!
Here's the proof: Dynamic Equilibrium happens when `Heat Added = Heat Lost`:
- `0.5 × Gap = 2.0°F` -> `Gap = 4.0°F`
- Since `Gap = 70.0 − Actual`, `Actual = 70.0 − 4.0 =` **66.0°F**!
- Double-check: At `66.0°F`, the heater adds `0.5 × 4.0 = +2.0°F`, the freezing window drains `-2.0°F`, and `Net Change = +2.0 − 2.0 = 0.0°F`!

Real systems do this all the time when a balancing loop fights a constant outside drain!

</details>

---

## Multiple Interacting Loops & Shifting Loop Dominance

In the real world, no Reinforcing loop can grow to infinity—there are not an infinite number of people on Earth, infinite servers, or infinite blades of grass!

Almost every exciting real-world system is a **tug-of-war** between a **Reinforcing (`R`)** loop trying to rocket upward and a **Balancing (`B`)** loop pushing back against a real-world limit.

Take a brand-new multiplayer indie game that suddenly goes viral! Watch the two loops hooked onto the exact same stock (`Active Players`):

```mermaid
flowchart LR
    Players["Active Players"] -->|"(+) Same - Loop R"| Invites["Friend Invites"]
    Invites -->|"(+) Same - Loop R"| Players

    Players -->|"(+) Same - Loop B"| Load["Server Load"]
    Load -->|"(+) Same - Loop B"| Lag["Game Lag"]
    Cap("Server Capacity") -->|"(-) Opposite"| Lag
    Lag -->|"(-) Opposite - Loop B"| Fun["Player Enjoyment"]
    Fun -->|"(+) Same - Loop B"| Players
```

Double-check both loops!
- **Loop R (Word-of-Mouth Hype):** `Active Players ->(+) Friend Invites ->(+) Active Players`. Count minuses: **0 (even) -> `R`!**
- **Loop B (Server Overload):** `Active Players ->(+) Server Load ->(+) Game Lag ->(-) Player Enjoyment ->(+) Active Players`. Count minuses: **1 (odd) -> `B`!** (And outside the loop, higher `Server Capacity` pushes `Game Lag` down: `-`.)

Now watch what happens over time—something System Dynamics calls **Shifting Loop Dominance**:

1. **Week 1 (100 players on servers built for 10,000):** Server Load is tiny, Game Lag is basically zero, so Loop B is fast asleep. **Loop R dominates!** Players invite friends -> active players explode exponentially!
2. **Week 4 (9,500 players crowding the servers):** Suddenly Server Load maxes out, Game Lag spikes into slideshows, Player Enjoyment tanks, and frustrated gamers log off. **Dominance shifts from Loop R to Loop B!** Growth slows down and flattens out at whatever player count the servers can smoothly handle.

That exact same handoff—**R dominates early, then B takes over**—happens with **Rabbits and Grass in a Meadow** (Loop R: more rabbits -> more baby rabbits; Loop B: more rabbits -> less grass per rabbit -> lower rabbit survival) and with **Smartphones spreading across a country**!

### Pause & Predict #3

Back to our viral indie game! Suppose the developers rush to rent 10× bigger servers, massively increasing `Server Capacity`.

Does that destroy Loop B forever—or what happens next in terms of **Shifting Loop Dominance**?

<details>
<summary>Check your prediction</summary>

It doesn't destroy Loop B forever—it temporarily puts Loop B back to sleep! With lag suddenly gone, **Loop R grabs dominance back** and player count skyrockets again—until either (1) players fill up the new 10× servers and wake Loop B up again, OR (2) another Balancing loop wakes up (like running out of new gamers who haven't tried the game yet!).

</details>

> **Try It Live in Your Playground!**
> Open **[lab.html](./lab.html)** and head to **Tab 2: Loops & The Scalding Shower**. Try Mode **(A) Reinforcing Snowball** and Mode **(B) Thermostat** to compare exponential rockets against smooth goal-seeking—and sneak a peek at Mode **(C) The Hotel Shower** before opening Module 04!

---

> **Common Trap to Watch Out For: Thinking "`R` = Good, `B` = Bad" (or "`+` Means Going Up")**
>
> Two sneaky mix-ups trip beginners up all the time:
> 1. **`R` is NOT automatically good, and `B` is NOT automatically bad!** A bullying rumor spreading through a school or snowballing credit-card debt is a Reinforcing loop (`R`), while your immune system cooling a fever or your thermostat keeping you warm is a Balancing loop (`B`).
> 2. **A `+` arrow does NOT mean "the variable increases"!** It means *"moves in the SAME direction."* If `Practice Hours` drops, `Practice Hours -->(+) Skill Level` predicts `Skill Level` drops too—both went down together, which is still a `+` link!

---

## 3-Bullet Recap

- **Link Polarities & Loop Polarity:** `+` (`S`) means same direction; `-` (`O`) means opposite direction. Count ONLY the `-` arrows around a closed loop: **even = Reinforcing (`R`)**, **odd = Balancing (`B`)**.
- **Two Universal Engines:** **Reinforcing loops (`R`)** amplify change into exponential growth or vicious spirals (estimate doubling time with `70 ÷ growth %`); **Balancing loops (`B`)** chase targets using `Gap = Goal − Actual`.
- **Shifting Loop Dominance:** Real systems usually hook `R` and `B` loops together—growth rockets early while `R` dominates, then slows and levels off as `B` takes over!

**Where we're heading next:** Hold on! If Balancing loops are supposed to glide smoothly to a goal like our calm living-room thermostat, then why does adjusting an unfamiliar hotel shower turn into a chaotic battle between icy-cold and lobster-boiling water? Because real systems hide one sneaky ingredient we haven't added yet: **Time Delays**. Let's jump into Act 2 with **[Module 04: Time Delays: The Secret Cause of Wobbles](./04-time-delays.md)**!

---

[<- Prev: Module 02](./02-stocks-and-flows.md) | [Course Home](./README.md) | [Next: Module 04 — Time Delays ->](./04-time-delays.md)
