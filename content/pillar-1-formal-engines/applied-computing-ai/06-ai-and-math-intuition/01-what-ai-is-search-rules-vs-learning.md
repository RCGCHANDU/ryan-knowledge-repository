# What AI Actually Is: Search, Rules, and Learning

> **Part 6, Chapter 1** | **Estimated read time:** 12 min
> **Prerequisites:** Basic programming ideas (if-statements, loops, trees/graphs from [Part 2](../02-programming-and-algorithms/02-data-structures-organizing-information.md))
> **What You'll Unlock:**
> - See how **AI**, **Machine Learning**, **Deep Learning**, and **Generative AI** fit inside each other like Russian nesting dolls.
> - Understand how classic game AI works using **Rule Engines**, **A* Pathfinding**, and **Minimax** game trees.
> - Discover why hand-written code fails at spotting a cat in a photo — and how Machine Learning flipped programming upside down.

---

## The 30-Second Big Picture

People throw the word **"AI"** at almost everything today — from video-game enemies chasing you around corners to chatbots writing poems. That makes AI sound like one mysterious, magical brain.

In reality, **Artificial Intelligence (AI)** — *computer programs designed to perform tasks that usually require human-like decision-making, problem-solving, or pattern recognition* — is a huge toolbox containing several completely different kinds of tools.

Some AI tools follow clever hand-written rules and search algorithms. Newer AI tools learn patterns directly from thousands or billions of examples. Knowing which tool is which immediately removes 90% of the hype and confusion.

---

## The Everyday Analogy

Imagine teaching a friend how to cook spaghetti versus teaching them how to recognize your dog in a crowd.

For spaghetti, you can write an exact recipe: *"Boil 4 cups of water. Add pasta. Wait 9 minutes. Drain."* Follow the steps and you win every time. That is **Rule-Based AI**.

Now try writing a strict step-by-step recipe to spot your dog in any photo: *"Check if it has two pointy ears... wait, what if one ear is flopped over? Check if it is brown... wait, what if it's standing in a shadow?"* Your recipe explodes into a million messy exceptions!

Instead, you just show your friend 50 photos of your dog and 50 photos of other dogs. Their brain spots the pattern automatically. That is **Machine Learning**.

---

## Step-by-Step Deep Dive

### 1. The Russian Nesting Dolls of AI

Before we dive into how AI works, let's untangle four buzzwords you hear everywhere. Think of them as **Russian nesting dolls** — each smaller doll sits neatly inside the bigger one:

```mermaid
flowchart TD
    AI["Artificial Intelligence (Any smart computer behavior: rules, search, or learning)"]
    ML["Machine Learning (Computers learning patterns from data instead of hand-coded rules)"]
    DL["Deep Learning (Machine Learning using multi-layered neural networks)"]
    GenAI["Generative AI (Deep Learning models that create new text, images, code, or audio)"]

    AI --> ML
    ML --> DL
    DL --> GenAI
```

Let's define each doll in one clean sentence:

- **Artificial Intelligence (AI):** The broadest umbrella — any technique that lets a computer make smart decisions, plan routes, play games, or understand the world.
- **Machine Learning (ML):** A branch of AI where instead of programming explicit rules, we feed the computer data so it discovers patterns on its own.
- **Deep Learning (DL):** A branch of ML that uses **neural networks** — *layers of simple math units loosely inspired by brain connections* — to learn rich patterns in images, sound, and text (we'll explore these in [Part 8](../08-deep-learning/01-neural-networks-and-backpropagation.md)).
- **Generative AI (GenAI):** A branch of Deep Learning focused on *creating* brand-new outputs — essays, paintings, songs, or code — rather than only sorting or scoring existing items (we'll explore these in [Part 9](../09-modern-ai-llms-agents/01-transformers-and-self-attention.md)).

Notice something important: **Every Generative AI system is Deep Learning, every Deep Learning system is Machine Learning, and all of them are AI — but NOT all AI is Machine Learning!**

---

### 2. Classical (Symbolic) AI: Rules and Expert Systems

From the 1950s through the 1990s, most AI was **Symbolic AI** (also called **Classical AI**) — *AI built by humans writing clear logic rules and structured knowledge using symbols and conditions*.

A **Rule Engine** (or **Expert System**) is simply a big, well-organized stack of `IF ... THEN ...` rules crafted by human experts.

For example, a simple Thermostat or Video-Game Guard might run on rules like:

- `IF player_distance < 10 AND guard_has_line_of_sight THEN chase_player`
- `IF guard_health < 20 THEN retreat_to_health_pack`
- `ELSE patrol_hallway`

Rule engines are **fast, predictable, and 100% explainable**. If a guard runs away, you can point to exact line 2 and say, *"Aha, its health dropped below 20!"*

Banks, airplanes, and medical alerts still use rule engines every single day whenever strict, guaranteed behavior matters.

---

### 3. Search Trees and A* Pathfinding in Video Games

What if there isn't a single `IF` rule for the answer, like finding the shortest route out of a maze? Classical AI turns the problem into a **Search Tree** — *a branching map of choices where each branch leads to a new possible state*.

In video games and GPS apps (like Google Maps), the superstar pathfinding algorithm is **A\* (pronounced "A-star")** — *a smart search algorithm that finds the shortest path by balancing how far you have already traveled with an estimate of how far is left*.

A* scores every candidate tile `n` using a super clean formula:

$$f(n) = g(n) + h(n)$$

Here is what every single symbol means:
- `n`: The tile (node) you are thinking about stepping onto next.
- `g(n)`: **Cost so far** — the exact number of steps it took to walk from the Start to tile `n`.
- `h(n)`: **Heuristic** — *a smart educated guess* of how many steps remain from tile `n` to the Goal (ignoring walls). On a grid where you walk Up/Down/Left/Right, we use **Manhattan distance**: `|x_goal - x_n| + |y_goal - y_n|` (like walking along city blocks!).
- `f(n)`: **Estimated total trip cost** if your path goes through tile `n`.

A* always explores the tile with the **smallest `f(n)`** next!

#### Concrete Numerical Walkthrough: Escaping a 3x3 Mini-Grid

Suppose your hero starts at `(0, 0)` and wants to reach the treasure at `(2, 2)`, avoiding a wall `#` at `(1, 1)`:

```text
Col:   0   1   2
Row 0: S   .   .
Row 1: .   #   .
Row 2: .   .   G
```

Let's score the first two moves from Start `(0, 0)`:
1. Step Right to `(0, 1)`:
   - `g = 1` step taken so far.
   - `h = |2 - 0| + |2 - 1| = 2 + 1 = 3` blocks left to Goal.
   - `f = 1 + 3 = 4`.
2. Step Down to `(1, 0)`:
   - `g = 1` step taken so far.
   - `h = |2 - 1| + |2 - 0| = 1 + 2 = 3` blocks left to Goal.
   - `f = 1 + 3 = 4`.

Both tie at `f = 4`, so A* picks `(0, 1)` and checks its neighbors:
- Going back to `(0, 0)` is worse (`g = 2`), and `(1, 1)` is a wall `#`.
- Step Right to `(0, 2)`: `g = 2`, `h = |2 - 0| + |2 - 2| = 2`, so `f = 2 + 2 = 4`.
- From `(0, 2)`, step Down to `(1, 2)`: `g = 3`, `h = 1`, `f = 4`.
- From `(1, 2)`, step Down to `(2, 2)` (Goal!): `g = 4`, `h = 0`, `f = 4`!

Notice how A* never wasted time exploring dead ends going *away* from the treasure — `h(n)` acted like a compass pulling the search straight toward the goal! (As long as `h(n)` never *overestimates* the true remaining distance, A* is mathematically guaranteed to find the shortest possible path!)

---

### 4. Minimax: How Computers Play Tic-Tac-Toe and Chess

What if someone is actively trying to *stop* you — like an opponent in Tic-Tac-Toe, Checkers, or Chess?

For two-player turn-based games, Classical AI uses **Minimax** — *an algorithm that imagines future moves ahead, assuming you pick the move that maximizes your score while your opponent picks the move that minimizes your score*.

Let's trace a real Tic-Tac-Toe endgame where it is **X's turn** (Player MAX), and **three** empty squares remain — **Square A**, **Square B**, and **Square C** (where A completes 3-in-a-row for X, and C completes 3-in-a-row for O). Suppose X is comparing candidate moves **Square A** and **Square B**:

- Score `+1` means **X wins**.
- Score `0` means **Draw**.
- Score `-1` means **O wins**.

```mermaid
flowchart TD
    Root["X's Turn (MAX picks highest)"]
    MoveA["X picks Square A (Immediate 3-in-a-row!) = Score +1"]
    MoveB["X picks Square B (O's Turn: MIN picks lowest)"]
    O1["O picks Square C (O gets 3-in-a-row!) = Score -1"]
    O2["O picks Square A (X forced onto C = Draw) = Score 0"]

    Root --> MoveA
    Root --> MoveB
    MoveB --> O1
    MoveB --> O2
```

Watch how Minimax works **from the bottom up**:
1. Under **Move B**, two empty squares remain (A and C) on **O's turn (MIN)**. O sees two options: picking Square C to win (`-1`), or picking Square A to block — forcing X into Square C for a Draw (`0`). Because O wants the *lowest* score for X, O will choose Square C (`-1`). So Move B gets a value of **`-1`**.
2. Under **Move A**, X immediately gets three-in-a-row: value **`+1`**.
3. Back at the top, **X (MAX)** compares Move A (`+1`) vs. Move B (`-1`), and happily chooses Move A (`+1`)!

In Chess, there are far too many possible games to look all the way to checkmate, so engines like early Deep Blue (which beat World Champion Garry Kasparov in 1997) combine Minimax with two clever tricks:
- **Depth limit + board score:** Look 10-20 moves ahead, then score who has better pieces and positions.
- **Alpha-Beta Pruning:** *Skipping branches of the search tree once you already know they can't beat a move you found earlier.* (If Move B already lets O trap your Queen, why waste time checking ten more terrible follow-ups under Move B?)

---

### 5. The Wall Classical AI Hit — And How ML Flipped the Script

Classical AI conquered route planning, algebra, and Chess. So why couldn't it recognize a simple photo of a cat?

Think about what a computer actually sees when you load a 200x200 pixel cat photo: a giant grid of **120,000 numbers** (Red, Green, Blue brightness values from `0` to `255`).

Now try writing `IF` rules on 120,000 numbers to detect a cat:
- What if the cat is orange, black, or hairless?
- What if the cat is curled into a ball, upside down, or peeking from inside a cardboard box?
- What if the room is dim, so every pixel number drops by 80?

Millions of edge cases crush human-written rules. That was the turning point that gave rise to modern **Machine Learning**, which literally **flipped the programming diagram**:

```mermaid
flowchart LR
    subgraph Classical["Classical Programming (Rules)"]
        D1["Input Data"] --> P1["Computer"]
        R1["Human-Written Rules"] --> P1
        P1 --> A1["Answers"]
    end

    subgraph ML["Machine Learning (Learning from Examples)"]
        D2["Input Data"] --> P2["Learning Algorithm"]
        A2["Correct Answers (Labels)"] --> P2
        P2 --> R2["Learned Rules (Model)"]
    end
```

Look closely at that diagram — it is one of the most important ideas in all of computer science:
- In **Classical Programming**, *you* write the rules, feed in data, and the computer spits out answers.
- In **Machine Learning**, you feed in data *plus* example answers, and the computer **discovers its own rules** (stored inside a mathematical recipe called a **model**).

Once the model finishes learning from thousands of cat and non-cat photos, you can show it a *brand-new* cat photo it has never seen, and it applies its learned rules to shout: *"98% sure that's a cat!"*

---

## Tiny Code / Hands-On Peek

Let's run the exact **A\* Pathfinding** mini-grid we walked through by hand! Notice how clean, readable, and rule-driven Classical AI is — zero machine learning required, just math and smart search.

```python
import heapq  # Gives us a fast priority queue (always pops the smallest score first)

# 0 = open tile, 1 = wall (#)
grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
]
start, goal = (0, 0), (2, 2)


def heuristic(pos, target):
    """Manhattan distance: city-block steps to goal (never overestimates)."""
    return abs(pos[0] - target[0]) + abs(pos[1] - target[1])


def a_star(grid_map, start_pos, goal_pos):
    rows, cols = len(grid_map), len(grid_map[0])
    # Priority queue holds tuples: (f_score, g_score, position, path_taken)
    frontier = [(heuristic(start_pos, goal_pos), 0, start_pos, [start_pos])]
    visited = set()

    while frontier:
        f, g, current, path = heapq.heappop(frontier)
        if current == goal_pos:
            return path, g  # Reached the treasure!
        if current in visited:
            continue
        visited.add(current)

        # Try moving Up, Down, Left, Right
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = current[0] + dr, current[1] + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid_map[nr][nc] == 0:
                new_g = g + 1
                new_f = new_g + heuristic((nr, nc), goal_pos)
                heapq.heappush(frontier, (new_f, new_g, (nr, nc), path + [(nr, nc)]))
    return None, -1


best_path, steps = a_star(grid, start, goal)
print(f"Shortest path ({steps} steps): {best_path}")
# Output: Shortest path (4 steps): [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
```

Try tweaking `grid` by adding another wall `1` at `(0, 2)` and watch A* automatically reroute around the bottom left instead!

---

## "Wait, What About...?"

### 1. "Wait — does AI actually 'think' or have feelings like humans?"
No! Whether an AI uses A* search, a rule engine, or a huge modern neural network, underneath the hood it is doing **fast arithmetic and pattern matching on numbers**. It doesn't feel happy when it wins Chess or bored when it sorts spam. It looks smart because math and patterns are remarkably powerful.

### 2. "If Machine Learning is so awesome, is Classical AI dead?"
Not even close! Classical AI is alive and thriving everywhere you want **speed, exact guarantees, and zero guesswork**:
- GPS apps and Minecraft mobs still use **A\*** (and variants) for pathfinding.
- Compilers, airplane safety checks, and fraud blocklists still use **rule engines**.
- Even modern world-champion game AIs like DeepMind's **AlphaZero** *combine* Deep Learning with classical **Tree Search**!

### 3. "Is ChatGPT the same thing as all of AI?"
No — ChatGPT is a **Large Language Model (LLM)**, which sits inside the innermost **Generative AI** nesting doll. Spotify's song recommendations, your phone's face unlock, self-driving lane trackers, and Chess bots are all AI too, even though they work very differently from a chatbot.

---

## Quick Cheat Sheet

| AI Approach | Core Idea | Best At | Struggles With |
| :--- | :--- | :--- | :--- |
| **Rule Engine (Symbolic AI)** | Humans write explicit `IF-THEN` rules | Safety rules, tax forms, clear game logic | Messy real-world data (photos, speech, slang) |
| **Search (A\* / Minimax)** | Explore future moves or map tiles with scores | Shortest paths, board games, puzzles | Problems without clear rules or crisp board states |
| **Machine Learning (ML)** | Learn rules automatically from labeled/unlabeled data | Predictions, spam filters, recommendations | Needs good data; can make mistakes on weird inputs |
| **Deep Learning (DL)** | Multi-layer neural networks learning complex features | Vision, speech, translation | Needs lots of data and GPU compute |
| **Generative AI (GenAI)** | Deep Learning models that synthesize new content | Writing, coding help, art, music | Can "hallucinate" confident-sounding wrong facts |

---

## 3-Question Self-Check

**1. Put these four terms in order from LARGEST umbrella to SMALLEST (most specific): Deep Learning, Artificial Intelligence, Generative AI, Machine Learning.**
<details>
<summary>Show Answer</summary>

**Artificial Intelligence > Machine Learning > Deep Learning > Generative AI.**
Each one is a specialized subset inside the previous one, like Russian nesting dolls!
</details>

**2. In A\* pathfinding (`f(n) = g(n) + h(n)`), suppose Tile X is 3 steps from the Start and roughly 5 steps from the Goal, while Tile Y is 2 steps from the Start and roughly 4 steps from the Goal. Which tile does A\* explore first?**
<details>
<summary>Show Answer</summary>

**Tile Y!**
- Tile X has `f = 3 + 5 = 8`.
- Tile Y has `f = 2 + 4 = 6`.
Because A\* always picks the tile with the **smallest** total estimated cost `f(n)`, it explores Tile Y first.
</details>

**3. What is the single biggest difference between Classical Programming and Machine Learning in terms of inputs and outputs?**
<details>
<summary>Show Answer</summary>

- **Classical Programming:** Input = `Data + Human Rules` -> Output = `Answers`.
- **Machine Learning:** Input = `Data + Example Answers` -> Output = `Learned Rules (a Model)`.
Machine Learning flips the script so the computer discovers the rules instead of humans hand-coding every edge case!
</details>

---

[Prev: UX, Accessibility & Engineering Ethics](../05-engineering-craft-and-devops/04-ux-accessibility-and-engineering-ethics.md) | [Home](../README.md) | [Next: Friendly Math for AI](./02-friendly-math-for-ai.md)
