[<- Prev: Module 01](./01-what-is-a-system.md) | [Course Home](./README.md) | [Next: Module 03 — Feedback Loops ->](./03-feedback-loops.md)

# Module 02: Stocks and Flows: The Bathtub Principle

*Estimated read time: 14 minutes*

> **Big Idea in One Sentence:** Everything in the world that builds up or drains down works like water in a bathtub—and telling the difference between how much is *in* the tub (a **stock**) and how fast it *moves* (a **flow**) beats the intuition of most college students.

---

## The Mystery of the Phone That Died While Plugged In

Ever had this happen, Ryan? Your phone is at 50% battery, so you plug it into a cheap USB port on a laptop—and then you fire up a heavy 3D game at maximum screen brightness. Twenty minutes later, you glance at the top corner of your screen and stare in disbelief.

Your battery is at **30%**—even though the little charging lightning bolt has been glowing the entire time!

How can a phone lose charge *while it is charging*?

Because your battery works just like a **bathtub**. The charger is a faucet pouring electricity **in**. Your game and bright screen are a drain letting electricity **out**. If the faucet pours in `+1% per minute` while the drain sucks out `3% per minute`, the water level in the tub drops by `-2% per minute`.

Welcome to **The Bathtub Principle**—the physical backbone of all System Dynamics.

---

## Stocks vs. Flows: The Freeze-Frame Test

Every System Dynamics model starts by sorting the world into two totally different kinds of quantities:

- **Stock (an accumulation):** The amount of "stuff" sitting in a container right now.
  - **The Freeze-Frame Test:** Imagine hitting **PAUSE** on the entire universe and taking a single photograph. Everything you could still count or measure in that frozen photo is a **stock**!
  - Examples: liters of water in a bathtub, percentage charge in a phone battery, dollars in your savings jar, books on your shelf, players currently logged into a game, carbon dioxide (`CO2`) floating in Earth's atmosphere.
- **Flow (a rate over time):** How fast stuff is pouring **into** (`Inflow`) or draining **out of** (`Outflow`) a stock.
  - **The Stopwatch Test:** You *cannot* measure a flow in a frozen photograph—you need a **stopwatch**! A flow always happens *per unit of time* (per second, per minute, per week, per year).
  - Examples: liters per minute from a faucet, battery `%` per minute from a charger, dollars per week of allowance, pages read per hour, shoppers walking into a store per minute.

Put inflows and outflows together, and you get the **Net Flow**:

$$\text{Net Flow} = \text{Inflow} - \text{Outflow}$$

Every bathtub in the universe—from your phone battery to Earth's oceans—obeys **Three Unbreakable Rules**:

1. **Inflow > Outflow** (`Net Flow > 0`) -> The Stock **rises**.
2. **Inflow < Outflow** (`Net Flow < 0`) -> The Stock **falls**.
3. **Inflow = Outflow** (`Net Flow = 0`) -> The Stock **stays steady**.

---

## Meet the Full Cast of a Stock-and-Flow Diagram

System dynamicists draw bathtubs using a standard set of clean symbols. Here is a real bathtub drawn as a **Stock-and-Flow Diagram**:

```mermaid
flowchart LR
    CityWater(["Cloud: City Water Supply"]) ==> Faucet{{"Inflow: Faucet (L/min)"}}
    Faucet ==> Tub["Stock: Water in Tub (Liters)"]
    Tub ==> Drain{{"Outflow: Drain (L/min)"}}
    Drain ==> Sewer(["Cloud: Sewer Pipe"])
    Knob("Converter: Faucet Knob Setting") -->|"Info Connector"| Faucet
    Tub -->|"Info: Eyes See Water Level"| Knob
```

Let's meet all five pieces in that picture:

1. **Stock** (`[ Rectangle ]`): The container—also called the **memory** of the system. Even if you shut off every flow right now, the stock stays right where it is. Stocks create **inertia** (you can't teleport a bathtub from empty to full in zero seconds; filling and draining take time!).
2. **Flow** (`{{ Valve }}` on thick pipes `==>`): The **only** way a stock can ever change. Nothing magically teleports into or out of a stock—it must travel through an inflow or an outflow pipe.
3. **Clouds** (`([ Source / Sink ])`): The edges of our map, called the **system boundary**. A cloud simply means *"stuff comes from here or leaves to here, and we don't need to track what happens outside our boundary"* (like the city reservoir before your faucet or the sewer after your drain).
4. **Converter / Auxiliary** (`( Helper )`): A helper number, constant, or calculation that influences a flow—like your faucet knob setting, screen brightness, or weekly allowance rule.
5. **Connector** (`--->`): A thin **information arrow**. Notice a huge difference between pipes and connectors: pipes move *physical stuff* (water leaves the source and enters the tub), while connectors only carry *information* (looking at your savings jar doesn't remove any money from the jar!).

### Pause & Predict #1

Use the **Freeze-Frame Test** (Snapshot = Stock; Needs a Stopwatch = Flow) to classify each of these six items:

1. Snow depth on the sidewalk (inches)
2. Snowfall rate during a blizzard (inches per hour)
3. Money sitting in your checking account (dollars)
4. Monthly streaming subscription fee (dollars per month)
5. Unread emails sitting in an inbox (emails)
6. *Tricky one!* The temperature of a mug of hot cocoa (degrees Fahrenheit)

<details>
<summary>Check your prediction</summary>

1. **Snow depth -> Stock.** Freeze time and you can stick a ruler in the snow and measure 6 inches.
2. **Snowfall rate -> Flow.** You need a stopwatch to measure 2 inches *per hour*—it's the inflow to the snowpack!
3. **Checking account balance -> Stock.** Freeze time and check the screen—that's your stored accumulation.
4. **Monthly subscription fee -> Flow.** It's an outflow of dollars *per month*.
5. **Unread emails -> Stock.** Freeze time and count the red notification badge! (Emails arriving per hour is the inflow; reading/deleting per hour is the outflow.)
6. **Hot cocoa temperature -> Stock!** Freeze time and dip a thermometer in—you get a snapshot reading right away. Temperature measures stored thermal energy inside the mug! (Heat escaping into the cool air in degrees per minute is the outflow.)

</details>

---

## Units & Dimensional Consistency: Your Built-In Error Detector

Here is one of the best tricks in science and engineering, and it takes 10 seconds to learn: **Dimensional Consistency** (always checking that your units match!).

The rule for every Stock-and-Flow pair is crystal clear:

> If a **Stock** is measured in **`Stuff`**, then EVERY inflow and outflow connected to it MUST be measured in **`Stuff / Time`** (using the exact same unit of *Stuff* and the same unit of *Time*!).

| System | Stock Unit (`Stuff`) | Flow Unit (`Stuff / Time`) |
| :--- | :--- | :--- |
| **Bathtub** | `liters` | `liters / minute` |
| **Phone Battery** | `% charge` (or `mAh`) | `% charge / minute` (or `mAh / minute`) |
| **Savings Jar** | `dollars` | `dollars / week` |
| **School Cafeteria Line** | `students` | `students / minute` |
| **Earth's Atmosphere** | `billion tons of CO2` | `billion tons of CO2 / year` |

Why does this rule save you from mistakes? Suppose someone tries to write:

`New Water = Old Water + Faucet Flow`

Check the units! That says `liters + (liters / minute)`—which makes as much sense as adding `10 apples + 5 miles per hour`! To turn a flow back into stuff, you **always** multiply by the amount of time that passed:

$$\text{Change in Stock} = (\text{Inflow} - \text{Outflow}) \times \text{Time}$$

Check those units now: `(liters / minute) × minutes = liters`! The minutes cancel out cleanly, leaving `liters + liters = liters`. (Remember that formula—in Module 09, it's going to unlock college calculus for you!)

---

## Dynamic Equilibrium: Stillness Built Out of Motion

Suppose a bathtub holds **40 liters** of water. The faucet is wide open pouring in **5 L/min**, and the drain is wide open letting out **5 L/min**.

- Is anything moving? **YES!** Five liters rush in and five liters rush out every single minute.
- Is the water level changing? **NO!** Because `Net Flow = 5 − 5 = 0 L/min`, the stock stays parked at 40 liters.

System thinkers call this **Dynamic Equilibrium** (or **Steady State**): *dynamic* because flows are actively rushing through, *equilibrium* because inflows and outflows balance to zero net change.

You see dynamic equilibrium everywhere once you look for it:
- A busy sneaker shop where **8 shoppers walk in** every minute and **8 shoppers walk out** every minute: the store stays steadily crowded with 40 people, even though it's brand-new people every few minutes!
- Your own body temperature holding steady at 98.6°F (37°C) because the heat your cells create equals the heat your skin releases into the air.

---

## Worked Example A: Ryan's Gaming-While-Charging Phone Battery

Let's track a real stock minute by minute! Suppose your phone starts at **50% battery** (Minute 0), and you test different chargers and apps over 5 minutes:

| Minute | What You're Doing | Inflow (`%/min`) | Outflow (`%/min`) | Net Flow (`In - Out`) | Battery Stock at End of Minute |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **Start (t = 0)** | Before plugging in | — | — | — | **50%** |
| **Min 1 (0 -> 1)** | Heavy 3D game + weak laptop USB | `+1` | `3` | `-2` | `50 + (-2) =` **48%** *(Falling!)* |
| **Min 2 (1 -> 2)** | Still gaming + weak laptop USB | `+1` | `3` | `-2` | `48 + (-2) =` **46%** *(Falling!)* |
| **Min 3 (2 -> 3)** | Still gaming + fast wall charger | `+3` | `3` | `0` | `46 + 0 =` **46%** *(Dynamic Equilibrium!)* |
| **Min 4 (3 -> 4)** | Closed game, watching light video | `+3` | `1` | `+2` | `46 + 2 =` **48%** *(Rising!)* |
| **Min 5 (4 -> 5)** | Screen turned off + fast charger | `+3` | `0` | `+3` | `48 + 3 =` **51%** *(Rising faster!)* |

Look at Minute 3: even with heavy electricity roaring into the battery (`+3%/min`) and roaring out into the game (`3%/min`), the stock sits perfectly still at **46%**.

---

## The Famous "Stock-Flow Failure": Can You Beat MIT Grad Students?

In 2000, MIT researchers **Linda Booth Sweeney** and **John Sterman** gave a deceptively simple bathtub graph quiz to MIT graduate students—brilliant adults with degrees in engineering, math, and physics.

The result shocked the academic world: **over half of MIT students got basic bathtub questions completely wrong!**

Why? Because human brains love **pattern matching**. People look at a graph of *inflow* rising and then falling, and their gut whispers: *"When the inflow graph peaks and starts dropping, the water in the tub must peak and start dropping too!"*

Let's see if YOU can beat MIT grad students right now!

### Pause & Predict #2 (The MIT Bathtub Challenge!)

Imagine a bathtub starting with **20 liters** of water (`t = 0`). The drain stays open at a constant **4 L/min** the whole time. You twist the faucet knob up to full blast, then slowly twist it all the way back down to zero:

- **Minute 1:** Faucet = `6 L/min`, Drain = `4 L/min`
- **Minute 2:** Faucet = `10 L/min`, Drain = `4 L/min` *(Faucet hits its maximum here!)*
- **Minute 3:** Faucet = `8 L/min`, Drain = `4 L/min` *(Faucet flow is now FALLING!)*
- **Minute 4:** Faucet = `6 L/min`, Drain = `4 L/min` *(Faucet flow is STILL falling!)*
- **Minute 5:** Faucet = `4 L/min`, Drain = `4 L/min` *(Faucet = Drain!)*
- **Minute 6:** Faucet = `2 L/min`, Drain = `4 L/min` *(Faucet < Drain!)*
- **Minute 7:** Faucet = `0 L/min`, Drain = `4 L/min`

Before scrolling down, lock in your two predictions:
1. Between **Minute 2 and Minute 4**, the faucet flow is *dropping* from 10 down to 6 L/min. Does the water level in the tub **rise** or **fall** during those minutes?
2. At what minute does the bathtub hold the **most** water—Minute 2 (when the faucet is strongest), or around Minute 4–5 (when the faucet finally drops down to match the drain)?

<details>
<summary>Check your prediction</summary>

1. **The water level RISES between Minute 2 and Minute 4!** Even though the faucet is being turned down (`10 -> 8 -> 6`), it is STILL pouring in *more* than the `4 L/min` drain (`8 > 4` and `6 > 4`). So net flow is still positive—the tub is still filling up, just more slowly!
2. **The bathtub reaches its maximum at Minute 4–5 (34 liters)—NOT Minute 2 (only 28 liters)!** In any bathtub, the stock keeps rising for as long as `Inflow > Outflow`, reaches its peak right when `Inflow = Outflow`, and ONLY starts falling once `Inflow` drops *below* `Outflow`!

If you got both right, you literally just beat the majority of MIT graduate students on their first try!

</details>

---

## Worked Example B: The Complete MIT Bathtub Pulse Table

Let's verify every single drop of water in that challenge:

| Minute Interval | Faucet Inflow (`L/min`) | Drain Outflow (`L/min`) | Net Flow (`In - Out`) | Water Stock at End of Minute (`Liters`) | What's Happening to the Tub? |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **Start (`t = 0`)** | — | — | — | **20 L** | Starting water level |
| **Min 1 (`0 -> 1`)** | 6 | 4 | `+2` | `20 + 2 =` **22 L** | Rising |
| **Min 2 (`1 -> 2`)** | **10** *(Inflow Peak)* | 4 | `+6` | `22 + 6 =` **28 L** | Rising **fastest** (not highest!) |
| **Min 3 (`2 -> 3`)** | 8 *(Falling!)* | 4 | `+4` | `28 + 4 =` **32 L** | **Still rising** (inflow > outflow) |
| **Min 4 (`3 -> 4`)** | 6 *(Falling!)* | 4 | `+2` | `32 + 2 =` **34 L** | **Still rising** to max height! |
| **Min 5 (`4 -> 5`)** | **4** *(In = Out)* | 4 | `0` | `34 + 0 =` **34 L** | **PEAK** (flat top while Inflow = Outflow) |
| **Min 6 (`5 -> 6`)** | 2 *(In < Out)* | 4 | `-2` | `34 - 2 =` **32 L** | **Finally falling!** |
| **Min 7 (`6 -> 7`)** | 0 | 4 | `-4` | `32 - 4 =` **28 L** | Falling faster |

*(Quick note on smooth vs. step-by-step graphs: in this 1-minute step table, the tub hits its 34-liter peak at `t = 4` and stays flat across Minute 5 where `Inflow = Outflow`. When inflows change smoothly second-by-second, the stock reaches its exact single peak at the exact instant the Inflow line crosses the Outflow line!)*

> **Try It Live in Your Playground!**
> Open **[lab.html](./lab.html)**, go to **Tab 1: Bathtub Lab**, and click the **"Pulse Test"** preset. Watch the water level rise right past the peak of the blue Inflow curve—and reach its highest point at the *exact* moment the blue Inflow line crosses the red Outflow line!

Why does this matter beyond bathrooms? Because the **Stock-Flow Failure** tricks world leaders on giant global problems:
- **Climate Change:** Earth's atmosphere is a CO₂ bathtub. Even if humanity cuts annual CO₂ emissions (inflow) by 25%, atmospheric CO₂ (the stock) **still keeps rising** for as long as emissions remain larger than what oceans and forests absorb (outflow)! (You'll simulate this in Module 08!)
- **Government Debt:** Cutting the yearly budget deficit (inflow of new debt) slows down how fast national debt grows—it does *not* make the total debt go down until spending drops below tax income.

### Pause & Predict #3

Ryan starts the month with **100 dollars** in his savings jar. He earns **20 dollars per week** mowing lawns. Last month he was spending **30 dollars per week** on snacks and game skins, so he decides to tighten his belt and cut his spending down to **25 dollars per week**.

1. After cutting his spending, will Ryan's savings jar go **up** or **down** over the next 4 weeks? How many dollars will be in the jar after 4 weeks?
2. What spending rate would put his savings jar into **Dynamic Equilibrium**?

<details>
<summary>Check your prediction</summary>

1. **Still DOWN!** Even though Ryan cut his outflow from 30 down to 25 dollars/week, his outflow (`25`) is still bigger than his inflow (`20`). His Net Flow is `20 − 25 = -5 dollars/week`. After 4 weeks: `100 + 4 × (-5) = 100 − 20 =` **80 dollars** left!
2. **20 dollars per week** puts him in Dynamic Equilibrium (`Net Flow = 20 − 20 = 0 dollars/week`, so his savings stays steady at 100 dollars). To actually *grow* his savings, spending must drop *below* 20 dollars/week!

</details>

---

> **Common Trap to Watch Out For: Confusing "Slowing the Inflow" with "Shrinking the Stock"**
>
> Next time you hear a news headline like *"Inflation slowed down this month!"* or *"New flu cases dropped this week!"* or *"Carbon emissions dipped slightly!"*, freeze and ask: **Are they talking about a FLOW or a STOCK?** Lowering an inflow only makes the bathtub fill *more slowly*. A stock never starts shrinking until **Inflow < Outflow**!

---

## 3-Bullet Recap

- **Stocks are snapshots (`Stuff`); Flows are rates (`Stuff / Time`).** Always check **Dimensional Consistency**—every flow attached to a stock must share its units per unit of time.
- **Net Flow = Inflow − Outflow.** Stocks rise whenever `Inflow > Outflow`, fall whenever `Inflow < Outflow`, and stay in **Dynamic Equilibrium** whenever `Inflow = Outflow`.
- **Beat the Stock-Flow Failure:** Even when an inflow is *falling*, the stock keeps rising until the inflow drops all the way down to match the outflow (where the stock peaks!).

**Where we're heading next:** So far, our bathtub faucet and drain only moved because *we* turned the knobs by hand. What happens when the water level inside a system reaches back out and turns its *own* faucet or drain? That's when systems come alive with **feedback loops**. Let's head into **[Module 03: Feedback Loops: The Engines of Change](./03-feedback-loops.md)**!

---

[<- Prev: Module 01](./01-what-is-a-system.md) | [Course Home](./README.md) | [Next: Module 03 — Feedback Loops ->](./03-feedback-loops.md)
