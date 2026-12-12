# Chapter 7: Causal Graphs and the Art of d-Separation

> **The Big Question:** If you draw a simple map of cause-and-effect arrows, can a handful of visual "valve rules" tell you—before you run a single formula—which variables are safe to control for and which ones will secretly poison your results?

**Estimated reading time:** ~15 minutes

**What You Need First:** Conditional probability and independence ($A \perp\!\!\!\perp B$, meaning "$A$ is independent of $B$") from [Chapter 2](../part1-probability/ch02-conditional-and-bayes.md), plus confounding and Berkson's Paradox from [Chapter 6](ch06-correlation-causation-and-ladder.md).

---

## 1. The Morning Wet-Grass Mystery

You step onto your front porch at 7:00 AM and notice the lawn is soaking wet.

Two completely unrelated things can make your lawn wet overnight:
1. Your family's **automatic sprinkler** turned on.
2. **It rained** overnight.

Suppose the sprinkler runs on a dumb clock timer—it has no weather sensor, so whether it turns on has nothing to do with rain. On any random morning, knowing the sprinkler ran tells you *zero* about whether it rained. They are independent.

Now watch what happens the instant you notice **the lawn is wet**:
- You walk over and check the sprinkler box—it's bone dry and switched OFF.
- Suddenly, you are **100% certain it rained last night!**

Wait a second! Two completely independent events (Sprinkler and Rain) just became *strongly connected* simply because you observed their shared result (Wet Grass)!

In Chapter 6, you met two opposite statistical surprises:
- Conditioning on a confounder (like Sprain Severity) **erased** a fake correlation.
- Conditioning on a shared gatekeeper (like Esports Tryout Admission) **created** a fake correlation!

How do you keep track of when "controlling for a variable" helps you and when it backfires? You don't have to memorize 50 special cases. You only need a map called a **Causal DAG** and **three tiny valve rules**.

---

## 2. Directed Acyclic Graphs (DAGs): Maps of Cause and Effect

A **Directed Acyclic Graph**—or **DAG**—is a diagram made of **nodes** (variables) connected by **one-way arrows**.

Let's break down the three words in plain English:
1. **Graph:** A collection of nodes (like `Rain`, `Sprinkler`, `Wet Grass`) connected by lines.
2. **Directed:** Every line has an arrowhead ($A \to B$), meaning "$A$ directly influences $B$"—not the other way around.
3. **Acyclic:** No arrow loops! You can never follow the arrows in a circle and return to where you started ($A \to B \to C \to A$ is illegal). Why? Because causes happen *before* their effects, and time doesn't run in circles. *(Wait: what about real-world feedback loops, like exercise improving energy and energy causing more exercise? Easy—you unroll them across time! $\text{Exercise}_{\text{Week 1}} \to \text{Energy}_{\text{Week 1}} \to \text{Exercise}_{\text{Week 2}} \to \text{Energy}_{\text{Week 2}}$. No cycles needed!)*

### What an Arrow Really Means (and What a *Missing* Arrow Means!)

An arrow $A \to B$ carries a sharp **structural meaning**: **$B$ "listens to" $A$ when nature decides $B$'s value.** If you reach in and wiggle $A$, $B$ might wiggle in response. Wiggling $B$, however, does nothing to $A$.

Here is a subtle secret that catches beginners off guard: **the strongest assumptions in a DAG are the arrows you LEAVE OUT!**
- Drawing $A \to B$ is actually a modest claim: "$A$ *might* have a direct causal effect on $B$ (even a small one)."
- Leaving out an arrow between $A$ and $C$ is a bold claim: "$A$ has **strictly zero** direct causal effect on $C$."

### Quick Family-Tree Vocabulary

DAGs borrow four handy words from family trees:
- **Parent:** $A$ is a parent of $B$ if there is a direct arrow $A \to B$.
- **Child:** $B$ is a child of $A$ if $A \to B$.
- **Ancestor:** Any node from which you can follow one or more forward arrows to reach $B$ (parents, grandparents, great-grandparents).
- **Descendant:** Any node you can reach by following forward arrows starting from $A$ (children, grandchildren, etc.).
- **Path:** Any unbroken chain of connected edges between two nodes, **ignoring which way the arrows point** (without visiting any node twice). A **directed (causal) path** follows arrows strictly forward ($A \to B \to C$); a **non-causal path** contains at least one arrow pointing the wrong way ($A \leftarrow B \to C$).

Think of paths in a DAG like **water pipes** connecting variables. Statistical association ("information" or correlation) flows through open pipes—even *against* the direction of the arrows! Our job is to learn which pipe junctions let information flow and which ones shut it off.

---

## 3. The Three Fundamental Junctions (The Valve Rules)

No matter how huge or tangled a causal DAG looks—even one with 100 variables—every single three-node bend along any path is one of just **three fundamental junctions**: a **Chain**, a **Fork**, or a **Collider**.

Let's test the valve rule for each one.

### Junction 1: The Chain (Mediator) — $A \to B \to C$

```mermaid
flowchart LR
    A["Study Hours (A)"] --> B["Concept Mastery (B)"] --> C["Exam Score (C)"]
```

- **Story:** Studying more ($A$) builds mastery ($B$), which raises your exam score ($C$). Here $B$ is a **mediator**—the stepping-stone carrying $A$'s effect to $C$.
- **Default state (Valve OPEN):** $A$ and $C$ are **correlated**. If I see you studied 10 hours, I predict a higher exam score.
- **Condition on $B$ (Valve CLOSED):** Suppose I already know your exact Concept Mastery ($B$) before the exam—say we only compare students who all achieved 90% mastery. Once $B$ is held fixed, learning how many hours you took to reach 90% mastery adds *zero* new information about your exam score!
- **Rule:** Conditioning on the middle node of a **Chain** **CLOSES** the pipe ($A \perp\!\!\!\perp C \mid B$, read "$A$ and $C$ are independent once you know $B$").

### Junction 2: The Fork (Confounder / Common Cause) — $A \leftarrow B \to C$

```mermaid
flowchart LR
    A["Ice Cream Sales (A)"]
    B["Summer Heat (B)"]
    C["Drownings (C)"]
    B --> A
    B --> C
```

- **Story:** Summer Heat ($B$) causes both Ice Cream Sales ($A$) and Drownings ($C$).
- **Default state (Valve OPEN):** $A$ and $C$ are **correlated** (even though neither causes the other!). Information flows *backward* from $A$ to $B$ ("high ice cream sales tell me it's hot") and *forward* from $B$ to $C$ ("hot weather predicts more drownings").
- **Condition on $B$ (Valve CLOSED):** Now hold the temperature fixed—look *only* at days that are exactly $85^\circ\text{F}$. On $85^\circ\text{F}$ days, ice cream sales tell you nothing extra about drownings!
- **Rule:** Conditioning on the middle node of a **Fork** **CLOSES** the pipe ($A \perp\!\!\!\perp C \mid B$).

### Junction 3: The Collider (Common Effect) — $A \to B \leftarrow C$

```mermaid
flowchart LR
    A["Sprinkler (A)"] --> B["Wet Grass (B)"]
    C["Rain (C)"] --> B
```

Notice the two arrowheads **colliding** head-on at $B$! A collider behaves in the **EXACT OPPOSITE** way from Chains and Forks:

- **Default state (Valve CLOSED!):** Without knowing whether the grass is wet, Sprinkler ($A$) and Rain ($C$) are completely **independent** ($A \perp\!\!\!\perp C$). Information coming from $A$ hits the head-on collision at $B$ and *stops dead*.
- **Condition on $B$ (Valve OPENS!):** The moment you condition on $B$ (observe that the grass *is* wet), the valve **swings wide open**! Sprinkler and Rain become dependent through **"explaining away"**: if you see wet grass and learn the sprinkler ran, you no longer need rain to explain it; if the sprinkler didn't run, it *must* have rained!

#### Worked Numerical Example: Watching a Collider Open

Let's prove this with exact numbers! Suppose on any random night:
- $P(\text{Sprinkler} = 1) = 0.20$ and $P(\text{Sprinkler} = 0) = 0.80$.
- $P(\text{Rain} = 1) = 0.20$ and $P(\text{Rain} = 0) = 0.80$.
- Sprinkler ($S$) and Rain ($R$) are **independent** ($S \perp\!\!\!\perp R$).
- The grass is wet ($W = 1$) whenever **at least one** of them happens ($S = 1$ OR $R = 1$).

Let's compute the four possible night outcomes by multiplying probabilities (since $S$ and $R$ are independent):

| Night Scenario | Probability | Wet Grass ($W$)? |
| :--- | :---: | :---: |
| Sprinkler ON ($S=1$), Rain ($R=1$) | $0.20 \times 0.20 = 0.04$ | **Yes ($W=1$)** |
| Sprinkler ON ($S=1$), No Rain ($R=0$) | $0.20 \times 0.80 = 0.16$ | **Yes ($W=1$)** |
| Sprinkler OFF ($S=0$), Rain ($R=1$) | $0.80 \times 0.20 = 0.16$ | **Yes ($W=1$)** |
| Sprinkler OFF ($S=0$), No Rain ($R=0$) | $0.80 \times 0.80 = 0.64$ | No ($W=0$) |

1. **Before observing Wet Grass ($W$ not conditioned on):**
   - Overall probability of rain: $P(R = 1) = 0.04 + 0.16 = 0.20$.
   - Given the sprinkler ran ($S=1$): $P(R = 1 \mid S = 1) = \frac{0.04}{0.04 + 0.16} = \frac{0.04}{0.20} = \mathbf{0.20}$.
   - Exact independence! Valve is **CLOSED**.

2. **Now condition on Wet Grass ($W = 1$):**
   - Total probability the grass is wet: $P(W = 1) = 0.04 + 0.16 + 0.16 = 0.36$.
   - Chance of rain given wet grass alone:
     $$P(R = 1 \mid W = 1) = \frac{0.04 + 0.16}{0.36} = \frac{0.20}{0.36} = \frac{5}{9} \approx \mathbf{55.6\%}$$
   - Now check what happens when we also learn the sprinkler's state:
     - If Sprinkler was **ON** ($S = 1$):
       $$P(R = 1 \mid W = 1, S = 1) = \frac{0.04}{0.04 + 0.16} = \frac{0.04}{0.20} = \mathbf{20\%}$$
       *(The sprinkler "explained away" the wet grass, dropping rain probability from $55.6\%$ back down to $20\%$!)*
     - If Sprinkler was **OFF** ($S = 0$):
       $$P(R = 1 \mid W = 1, S = 0) = \frac{0.16}{0.16} = \mathbf{100\%}$$
       *(Nothing else could have wet the lawn—it had to be rain!)*

Look at those numbers: given $W = 1$, $P(R=1 \mid W=1, S=1) = 20\%$ is wildly different from $P(R=1 \mid W=1, S=0) = 100\%$. Conditioning on the collider $W$ blasted the valve wide open!

*(Bonus twist! What if you don't look at the grass directly, but you notice your dog came inside with **Muddy Paws** ($D$), where $\text{Wet Grass} \to \text{Muddy Paws}$? Because Muddy Paws is a **descendant** of Wet Grass, observing Muddy Paws gives you a strong clue that the grass is wet—so conditioning on a **descendant of a collider** ALSO opens the valve!)*

### Summary Table: The Valve Rules

| Junction | Shape | Default (Unconditioned) | If You Condition on $B$ (or Descendant of $B$) |
| :--- | :---: | :---: | :---: |
| **Chain** | $A \to B \to C$ | **OPEN** (flowing) | **CLOSED** (blocked) — *when conditioning on $B$* |
| **Fork** | $A \leftarrow B \to C$ | **OPEN** (flowing) | **CLOSED** (blocked) — *when conditioning on $B$* |
| **Collider** | $A \to B \leftarrow C$ | **CLOSED** (blocked!) | **OPEN** (unblocked!) — *conditioning on $B$ OR any descendant of $B$!* |

Notice that Berkson's Paradox from Chapter 6 was just a **Collider** in disguise: $\text{Great Aim} \to \text{Admitted to Team} \leftarrow \text{Great Strategy}$! Looking only at admitted players conditioned on the collider!

---

## 4. The Complete Visual d-Separation Algorithm

What if two variables $X$ and $Y$ are connected by **multiple** long, winding paths? Judea Pearl's **d-separation** ("directional separation") algorithm tells you whether $X$ and $Y$ are guaranteed to be conditionally independent given any conditioning set $Z$.

Here is the complete 3-step visual recipe:

1. **Trace every path** between $X$ and $Y$ (ignoring arrow directions, never revisiting a node).
2. **Test each path** against your conditioning set $Z$. A path is **BLOCKED** if it contains **at least one blocked node**:
   - A **non-collider** (chain or fork) on the path is blocked if it **IS in $Z$**.
   - A **collider** on the path is blocked if **NEITHER the collider NOR any of its descendants is in $Z$**.
   *(If even one single node on a path is blocked, that entire pipe is shut off!)*
3. **Verdict:**
   - If **ALL** paths between $X$ and $Y$ are blocked by $Z$, then $X$ and $Y$ are **d-separated** given $Z$ (written $X \perp\!\!\!\perp_d Y \mid Z$). That guarantees statistical conditional independence: $X \perp\!\!\!\perp Y \mid Z$.
   - If **AT LEAST ONE** path stays completely unblocked (open), then $X$ and $Y$ are **d-connected** given $Z$, meaning correlation can flow between them.

> **Level-Up Math (Optional Deep Dive):** In any probability distribution $P$ that is **Markov compatible** with a DAG $G$ (meaning the joint distribution factorizes as $P(V_1, \dots, V_n) = \prod_{i=1}^n P(V_i \mid \text{Parents}_G(V_i))$), d-separation implies conditional independence:
> $$X \perp\!\!\!\perp_d Y \mid Z \quad \Longrightarrow \quad X \perp\!\!\!\perp_P Y \mid Z.$$
> The converse (every conditional independence in $P$ corresponds to a d-separation in $G$) is called **Faithfulness**. Faithfulness holds almost everywhere in nature, failing only in fragile "exact cancellation" coincidences where two open paths happen to have equal and opposite numerical effects that cancel out to zero.

### Worked Walkthrough: Testing Paths in a 6-Node Graph

Consider this 6-node causal graph:

```mermaid
flowchart LR
    W["Weather (W)"] --> X["Bike Ride (X)"]
    W --> M["Traffic (M)"]
    X --> C["Late to Class (C)"]
    M --> C
    M --> Y["Bus Delay (Y)"]
    C --> D["Detention Slip (D)"]
```

Let's check whether **Bike Ride ($X$)** and **Bus Delay ($Y$)** are d-separated under three different conditioning sets!

First, list **every path** between $X$ and $Y$ (ignoring arrow directions):
- **Path 1:** $X \leftarrow W \to M \to Y$
- **Path 2:** $X \to C \leftarrow M \to Y$

Now test each conditioning set $Z$:

1. **Test A: $Z = \emptyset$ (condition on nothing)**
   - *Path 1* ($X \leftarrow W \to M \to Y$): $W$ is a Fork (not in $Z \implies$ open); $M$ is a Chain (not in $Z \implies$ open). **Path 1 is OPEN.**
   - *Path 2* ($X \to C \leftarrow M \to Y$): $C$ is a Collider (neither $C$ nor its descendant $D$ is in $Z \implies$ blocked!). **Path 2 is BLOCKED.**
   - **Verdict:** Because Path 1 is open, $X$ and $Y$ are **d-connected** (likely correlated).

2. **Test B: $Z = \{W\}$ (condition on Weather)**
   - *Path 1* ($X \leftarrow W \to M \to Y$): Fork $W$ IS in $Z \implies$ **BLOCKED!**
   - *Path 2* ($X \to C \leftarrow M \to Y$): Collider $C$ (and its descendant $D$) are NOT in $Z \implies$ **BLOCKED!**
   - **Verdict:** ALL paths are blocked! $X \perp\!\!\!\perp_d Y \mid W$.

3. **Test C: $Z = \{W, D\}$ (condition on Weather AND Detention Slip!)**
   - *Path 1* ($X \leftarrow W \to M \to Y$): Fork $W$ IS in $Z \implies$ **BLOCKED.**
   - *Path 2* ($X \to C \leftarrow M \to Y$): Look at collider $C$! Its descendant $D$ IS in $Z$, which **OPENS** collider $C$! And $M$ is a Fork on this path ($C \leftarrow M \to Y$) which is NOT in $Z$, so $M$ is open too! **Path 2 is now OPEN!**
   - **Verdict:** Adding $D$ broke our clean separation! $X$ and $Y$ are **d-connected** given $\{W, D\}$. *(To block Path 2 again while conditioning on $D$, you would also have to condition on $M$!)*

> **Pause & Predict #1:** Using the exact same 6-node DAG above, suppose you condition ONLY on **Traffic**: $Z = \{M\}$. Are $X$ and $Y$ d-separated? Check BOTH paths!
>
> <details>
> <summary>Check your thinking</summary>
>
> **YES—$X$ and $Y$ ARE d-separated given $Z = \{M\}$!**
> - *Path 1* ($X \leftarrow W \to M \to Y$): $M$ is a **Chain** node on this path, and $M \in Z$, so $M$ **BLOCKS** Path 1.
> - *Path 2* ($X \to C \leftarrow M \to Y$): Even better—this path is doubly blocked! Collider $C$ (and its descendant $D$) are not in $Z$ (blocked), AND Fork $M$ is in $Z$ (blocked).
> Both paths are blocked, so $X \perp\!\!\!\perp_d Y \mid M$.
>
> </details>

---

## 5. Good Controls vs. Bad Controls

For decades, many researchers followed a dangerous folk rule: *"Throw every variable you measured into your control list—more controls can only make your estimate cleaner!"*

With d-separation in your hands, you now know why that folk rule is **dead wrong**. When your goal is to measure the **total causal effect of $X$ on $Y$**, you want:
- **ALL causal (directed) paths** from $X$ to $Y$ to stay **OPEN**.
- **ALL non-causal (backdoor) paths** between $X$ and $Y$ to be **BLOCKED**.

Let's sort controls into **Good Controls** and the **Four Classic Bad Controls**.

### The Good Controls

1. **Confounders (Forks):** $X \leftarrow Z \to Y$.
   - *Action:* **Control for $Z$!** It closes the non-causal backdoor path without touching the causal path $X \to Y$. (Example: controlling for Sprain Severity in Chapter 6.)
2. **Precision Variables (Pure Causes of $Y$):** $W \to Y$ (not connected to $X$).
   - *Action:* **Safe (and helpful) to control for $W$.** $W$ does not open any backdoor path, and explaining away $W$'s variation reduces random noise in your estimate of $X \to Y$.

### Bad Control #1: Overcontrol Bias (Controlling for a Mediator)

```mermaid
flowchart LR
    X["New Study Method (X)"] --> M["Practice Problems Solved (M)"] --> Y["Math Grade (Y)"]
```

Suppose a new study app ($X$) works *because* its streak rewards make students solve more practice problems ($M$), which boosts Math Grades ($Y$). If you "control for Practice Problems Solved ($M$)," you **close the very chain** carrying $X$'s effect to $Y$! The app will look completely useless even though it genuinely raised grades.
- **Rule:** Never control for a **mediator** (or a descendant of a mediator) if you want the *total* causal effect of $X$ on $Y$.

### Bad Control #2: Collider Bias

```mermaid
flowchart LR
    X["Homework Time (X)"] --> C["Honor Roll (C)"]
    Y["Test-Taking Speed (Y)"] --> C
    X --> Y
```

Suppose $X$ causes $Y$, and *both* $X$ and $Y$ influence whether a student makes the Honor Roll ($C$). If you restrict your study to Honor Roll students (or control for $C$), you **open the non-causal path** $X \to C \leftarrow Y$, mixing a fake negative correlation right into your real causal estimate!

### Bad Control #3: Controlling for a Descendant of a Collider

Suppose you don't control for Honor Roll ($C$) directly, but you control for **Got a Principal's Certificate ($D$)** where $C \to D$. Because $D$ is a descendant of collider $C$, conditioning on $D$ *still* partially opens the collider path $X \to C \leftarrow Y$ and injects bias!

### Bad Control #4: M-Bias (The Pre-Treatment Collider Trap!)

Many people think: *"Okay, fine—I won't control for anything measured AFTER treatment $X$. As long as variable $M$ happened BEFORE $X$, it MUST be safe to control for, right?"*

**WRONG!** Meet the notorious **M-Graph** (look at its capital-"M" shape!):

```mermaid
flowchart TD
    U1["Math Talent (U1)"] --> X["Joins Robotics Club (X)"]
    U1 --> M["6th-Grade Honors Showcase (M)"]
    U2["Art Talent (U2)"] --> M
    U2 --> Y["Wins 7th-Grade Painting Prize (Y)"]
```

Look closely at the timeline and the arrows:
- $U_1$ (unmeasured Math Talent) and $U_2$ (unmeasured Art Talent) are completely **independent** ($50\%$ each).
- In **6th grade**, students with Math Talent OR Art Talent ($U_1=1$ or $U_2=1$) get invited to the **Honors Showcase ($M$)** — notice $M$ happened a full year *before* $X$ and $Y$!
- In **7th grade**, Math Talent encourages joining **Robotics Club ($X$)** ($80\%$ join if $U_1=1$, $20\%$ if $U_1=0$), and Art Talent helps win the **Painting Prize ($Y$)** ($80\%$ win if $U_2=1$, $20\%$ if $U_2=0$).
- There is **ZERO arrow** from Robotics Club ($X$) to Painting Prize ($Y$). The true causal effect is **$0\%$**.

Now look at the single path between $X$ and $Y$:
$$X \leftarrow U_1 \to M \leftarrow U_2 \to Y$$
$M$ is a **collider** sitting right in the middle of that M-shaped path!

#### Seeing M-Bias in Action

1. **Do NOT control for $M$ (leave collider CLOSED):**
   Because Math Talent ($U_1$) and Art Talent ($U_2$) are independent, Robotics Club ($X$) and Painting Prize ($Y$) are completely independent:
   - $P(Y = 1 \mid X = 1) = 50\%$
   - $P(Y = 1 \mid X = 0) = 50\%$
   - Estimated effect $= 50\% - 50\% = \mathbf{0\%}$. **Exact truth!**

2. **Now "play it safe" and control for pre-treatment $M$ (OPENS collider $M$!):**
   - **Not in 6th-Grade Showcase ($M = 0$, $25\%$ of students):** Here $U_1=0$ and $U_2=0$ for everyone, so both Robotics and non-Robotics students win the painting prize $20\%$ of the time. Difference $= \mathbf{0\%}$.
   - **In 6th-Grade Showcase ($M = 1$, $75\%$ of students):** Think about why someone got into the Showcase! If a Showcase student did *not* join Robotics ($X=0$), that is a strong clue they lacked Math Talent—which means they almost certainly got in for **Art Talent**! As a result, inside the Showcase:
     - Robotics students ($X = 1$) win the Painting Prize **$53.3\%$** of the time ($\frac{8}{15}$).
     - Non-Robotics students ($X = 0$) win the Painting Prize **$70.0\%$** of the time ($\frac{7}{10}$).
     - Fake difference inside the Showcase: $53.3\% - 70.0\% = \mathbf{-16.7\%}$ (exact: $-\frac{1}{6}$)!
   - **Combined weighted average across both Showcase groups** ($25\%$ with $0\%$ gap and $75\%$ with $-\frac{1}{6}$ gap):
     $$0.25(0\%) + 0.75\left(-\frac{1}{6}\right) = -\frac{1}{8} = \mathbf{-12.5\text{ percentage points!}}$$

Controlling for a variable measured a *full year before treatment* invented a fake $-12.5$ percentage-point penalty on Robotics Club!

> **Level-Up Math (Optional Deep Dive):** Want to verify the exact $53.3\%$ and $70.0\%$ numbers inside the 6th-Grade Showcase ($M = 1$)? Three equally likely combinations of $(U_1, U_2)$ enter the Showcase—$(1,1)$, $(1,0)$, and $(0,1)$, each occurring with probability $0.25$:
> - **Probability of $(X=1, M=1)$:** $0.25(0.8) + 0.25(0.8) + 0.25(0.2) = 0.20 + 0.20 + 0.05 = 0.45$.
> - **Probability of $(Y=1, X=1, M=1)$:** $0.25(0.8 \times 0.8) + 0.25(0.8 \times 0.2) + 0.25(0.2 \times 0.8) = 0.16 + 0.04 + 0.04 = 0.24 \implies P(Y=1 \mid X=1, M=1) = \frac{0.24}{0.45} = \frac{8}{15} \approx 53.3\%$.
> - **Probability of $(X=0, M=1)$:** $0.25(0.2) + 0.25(0.2) + 0.25(0.8) = 0.05 + 0.05 + 0.20 = 0.30$.
> - **Probability of $(Y=1, X=0, M=1)$:** $0.25(0.2 \times 0.8) + 0.25(0.2 \times 0.2) + 0.25(0.8 \times 0.8) = 0.04 + 0.01 + 0.16 = 0.21 \implies P(Y=1 \mid X=0, M=1) = \frac{0.21}{0.30} = \frac{7}{10} = 70.0\%$.
> Notice we weighted the two subgroups by their population shares ($0.25$ and $0.75$)—a technique called *standardization* that we will unpack in full in Chapter 9.

> **Pause & Predict #2:** Look at the M-Graph above again ($X \leftarrow U_1 \to M \leftarrow U_2 \to Y$). Suppose you DO accidentally control for $M$, opening the collider—is there any way to close the path back up *if* you had also measured $U_1$ (Math Talent)?
>
> <details>
> <summary>Check your thinking</summary>
>
> **YES!** On the path $X \leftarrow U_1 \to M \leftarrow U_2 \to Y$, node $U_1$ is a **Fork** ($X \leftarrow U_1 \to M$). If you control for $\{M, U_1\}$ together, conditioning on $U_1$ **closes** the fork and re-blocks the path! (Controlling for $\{M, U_2\}$ would also re-block it.) M-bias only traps you when both $U_1$ and $U_2$ are *unmeasured* and you control for $M$ alone.
>
> </details>

> **Pause & Predict #3:** A researcher wants to estimate the total causal effect of **Daily Exercise ($X$)** on **Resting Heart Rate ($Y$)**. Consider three candidate control variables:
> - **Age ($A$):** $A \to X$ and $A \to Y$.
> - **Fitness Level ($F$):** $X \to F \to Y$.
> - **Wearable Watch Ownership ($W$):** $X \to W \leftarrow Y$ *(people who exercise a lot OR have unusual heart rates buy smartwatches)*.
>
> Which variable(s) should the researcher control for, and which must they AVOID?
>
> <details>
> <summary>Check your thinking</summary>
>
> - **Control for Age ($A$):** Good control! $A$ is a classic **confounder (Fork)** creating a non-causal path $X \leftarrow A \to Y$. Conditioning on $A$ closes it.
> - **AVOID Fitness Level ($F$):** Bad control! $F$ is a **mediator (Chain)** carrying the actual causal effect of exercise to heart rate. Controlling for $F$ causes overcontrol bias.
> - **AVOID Wearable Watch Ownership ($W$):** Bad control! $W$ is a **collider**. Controlling for $W$ (or only analyzing data from smartwatch users!) opens the non-causal path $X \to W \leftarrow Y$ and injects collider bias!
>
> </details>

---

## 6. Watch Out! Common Traps

1. **Trap: "Controlling for more variables always reduces bias."**
   *Correction:* Never toss variables into a model blindly! Controlling for a mediator strips away the effect you want to measure; controlling for a collider (even a *pre-treatment* collider in M-bias!) invents bias that wasn't there before.
2. **Trap: "A variable is permanently a collider or permanently a chain across the entire graph."**
   *Correction:* Whether a node is a chain, fork, or collider depends on the **specific path** you are tracing! Look back at our 6-node Traffic example: node $M$ was a **Chain** on Path 1 ($X \leftarrow W \to M \to Y$), but a **Fork** on Path 2 ($X \to C \leftarrow M \to Y$)! Always check each path one at a time.
3. **Trap: "Forgetting to check descendants of colliders."**
   *Correction:* If collider $C$ is NOT in your control set $Z$, don't celebrate too fast—check if any child or grandchild of $C$ is in $Z$! Conditioning on a descendant of $C$ still opens the collider valve.

---

## Chapter Takeaways

- A **Causal DAG** maps cause-and-effect assumptions with one-way arrows ($A \to B$) and no cycles. Missing arrows represent bold assumptions of zero direct causation.
- Every path is built from three junctions with exact **valve rules**:
  - **Chains** ($A \to B \to C$) and **Forks** ($A \leftarrow B \to C$) start **open** and **close** when you condition on $B$.
  - **Colliders** ($A \to B \leftarrow C$) start **closed** and **open** when you condition on $B$ or any descendant of $B$.
- **d-Separation** tests whether *all* paths between $X$ and $Y$ are blocked given $Z$; if so, $X$ and $Y$ are guaranteed conditionally independent ($X \perp\!\!\!\perp Y \mid Z$).
- **Good controls** block confounders (or explain pure outcome noise). **Bad controls**—mediators, colliders, collider descendants, and pre-treatment M-bias colliders—distort or destroy your causal estimate.

**Next Up:** Causal graphs show us *why* non-causal paths corrupt observational data—so what if we could simply snip every incoming arrow into our treatment with a single coin flip? In **Chapter 8 (Potential Outcomes and the Power of Experiments)**, you will meet the Neyman-Rubin framework of parallel worlds and discover why Randomized Controlled Trials are the sharpest causal scalpel ever invented.
