# Chapter 2.2: Data Structures — Organizing Information

**Estimated Read Time:** 14 minutes  
**Prerequisites:** [Chapter 2.1: Programming Languages and Core Concepts](./01-programming-languages-and-core-concepts.md)  
**What You'll Unlock:**
- Why picking the right **data structure** can make a slow program run **10,000 times faster** without buying a faster CPU.
- Visual mental models for the **8 legendary containers**: Arrays, Linked Lists, Stacks, Queues, Hash Maps, Trees, Heaps, and Graphs.
- A pocket **"Which Container Do I Pick?"** decision chart used in real engineering and interviews.

---

## The 30-Second Big Picture

Imagine storing 50,000 Pokémon cards by dumping them into one gigantic cardboard box. Finding Pikachu could take an hour! Now imagine sorting them into an alphabetical binder, or giving every card a labeled slot by ID number — you grab Pikachu in **1 second**.

A **data structure** is simply a smart way of organizing data in memory so the operations you do *most often* (searching, inserting, removing, or finding the highest priority) are lightning fast.

Every fast app you love — Google Maps, Instagram, Spotify, Minecraft — is powered by choosing the exact right container for the job.

---

## The Everyday Analogy: Organizing a School Backpack vs. a Library

You already use data structures in real life without calling them that!

- **School Lockers in a Row (`Array`):** Every locker has a number (`0, 1, 2...`). Want locker #47? Walk straight to it in one instant jump!
- **A Scavenger Hunt (`Linked List`):** Clue #1 tells you where Clue #2 is hidden, which points to Clue #3. Easy to sneak a new clue in the middle, but you can't jump straight to Clue #47 without following the chain.
- **A Stack of Cafeteria Trays (`Stack`):** You always grab the **top** tray — the **last** one put down is the **first** one picked up.
- **A Roller-Coaster Line (`Queue`):** Fair and orderly — the **first** person in line gets on the ride **first**.
- **A Coat Check Ticket (`Hash Map`):** Hand over ticket `"Ryan"`, and the attendant reaches straight to your exact hook in 1 second!

---

## Step-by-Step Deep Dive

### 1. Arrays (and Python Lists): Numbered Lockers

An **array** stores items side-by-side in one continuous strip of RAM, numbered starting at index **`0`**.

- **Superpower:** **Instant lookup by index!** Since all items sit right next to each other, the CPU computes `start_address + (index × item_size)` in a single math step — jumping to slot `5,000` is just as fast as slot `0`.
- **Weakness:** Inserting or deleting an item in the *middle* forces every item after it to scoot over one locker — slow on huge lists!

### 2. Linked Lists: The Chain of Clues

A **linked list** stores each item inside a **node** containing two things: the **value** and a **pointer** (memory address) pointing to the *next* node. Nodes can live anywhere in RAM!

- **Superpower:** Inserting or removing at the front (or a spot you're already holding) just rewires two arrows — zero scooting!
- **Weakness:** No instant jump to item #50 — you must hop node by node from the start.

### 3. Stacks (LIFO): Last-In, First-Out

A **stack** only lets you add (`push`) and remove (`pop`) items from the **top** — **LIFO (Last-In, First-Out)**.

Where do computers use stacks constantly?
- **Ctrl+Z (Undo):** Every edit gets pushed onto a stack; pressing Undo pops the *most recent* edit first!
- **Browser Back Button** and **Function Call Stack** (keeping track of active function calls and recursion!).

### 4. Queues (FIFO): First-In, First-Out

A **queue** adds new items to the **back** (`enqueue`) and removes items from the **front** (`dequeue`) — **FIFO (First-In, First-Out)**.

Where do queues shine?
- **Printer jobs**, **matchmaking lobbies** in online games, and **handling incoming web requests** fairly in order.

### 5. Hash Maps (Dictionaries): The Instant Lookup Machine

A **hash map** (called a `dict` in Python or `Object`/`Map` in JavaScript) stores **`key → value`** pairs — like `"Ryan" → 9850` (high score).

How does it find `"Ryan"` instantly out of 1,000,000 players without scanning all of them?

It runs the key `"Ryan"` through a **hash function** — a tiny math blender that converts `"Ryan"` into an array slot number (say, slot `742`)! Checking slot `742` takes **1 step**! *(And if two different keys accidentally land on the same slot — called a **hash collision** — the map neatly stores a tiny mini-list in that bucket so nothing is ever lost.)*

### 6. Trees & Binary Search Trees (BSTs): Smart Hierarchies

A **tree** organizes data top-down from a single **root** node branching into **children** (just like folders on your computer!). Nodes with no children are called **leaves**.

A **Binary Search Tree (BST)** adds one magic rule at every node:
- Everything in the **left** branch is **smaller**.
- Everything in the **right** branch is **larger**.

```mermaid
flowchart TD
    R["Root: 50"] --> L["Left: 30"]
    R --> RI["Right: 70"]
    L --> LL["Leaf: 20"]
    L --> LR["Leaf: 40"]
    RI --> RL["Leaf: 60"]
    RI --> RR["Leaf: 80"]
```

Want to find `60` in the tree above? Start at `50` → `60 > 50`, go right to `70` → `60 < 70`, go left to `60` → **Found in 3 hops!** Every single hop cuts the remaining search space in half!

### 7. Heaps (Priority Queues): The VIP Line

What if a hospital ER doesn't want a regular FIFO queue, because a patient with a broken arm needs attention *before* someone with a paper cut?

A **heap** (usually a **Min-Heap** or **Max-Heap**) is a special compact tree that always keeps the **smallest** (or **largest**) item right at the **root**! Peeking at the #1 most urgent item is instant, and grabbing it automatically bubbles the next most urgent item to the top in just a few hops.

### 8. Graphs: Webs of Connections

A **graph** is the most flexible structure of all: a set of **nodes (vertices)** connected by **edges (links)** in *any* web-like pattern — cycles and shortcuts allowed!

- **Unweighted Graph:** Friends on a social network (`Ryan` connected to `Maya` connected to `Leo`).
- **Weighted Graph:** Cities on Google Maps where each road edge has a travel time in minutes (like `Home --12 min--> School`).
- **Directed Graph:** One-way streets or web links (`Page A → Page B`).

```mermaid
flowchart LR
    H["Home"] ---|"5 min"| P["Park"]
    H ---|"12 min"| S["School"]
    P ---|"4 min"| S
    S ---|"8 min"| L["Library"]
```

Look at that mini-map! Going directly `Home → School` takes `12 min`, while detouring `Home → Park → School` takes only `5 + 4 = 9 min`! (In the next chapter, you'll learn Dijkstra's algorithm — how GPS discovers that shortcut automatically!)

---

## Tiny Code / Hands-On Peek

Python comes packed with clean, production-grade versions of these data structures right out of the box:

```python
from collections import deque
import heapq

# 1. Dynamic Array (Python list): instant index lookup
lockers = ["Math Book", "Soccer Ball", "Headphones"]
print("Locker 1:", lockers[1])

# 2. Stack (LIFO): Undo history using list.append() and list.pop()
undo_stack = []
undo_stack.append("Typed 'Hello'")
undo_stack.append("Deleted typo")
print("Undo pops last action:", undo_stack.pop())

# 3. Queue (FIFO): Fast roller-coaster line using deque
ride_queue = deque(["Ryan", "Maya", "Leo"])
print("Next on ride:", ride_queue.popleft())

# 4. Hash Map (dict): Instant lookup by key!
high_scores = {"Ryan": 9850, "Maya": 10200, "Leo": 8900}
print("Maya's score:", high_scores["Maya"])

# 5. Min-Heap (Priority Queue): Always pops smallest priority number first!
er_triage = []
heapq.heappush(er_triage, (3, "Paper cut"))
heapq.heappush(er_triage, (1, "Broken arm"))
heapq.heappush(er_triage, (2, "High fever"))
print("Most urgent patient:", heapq.heappop(er_triage))

# 6. Weighted Graph (Adjacency Dictionary): Road map with travel minutes
city_map = {
    "Home": [("Park", 5), ("School", 12)],
    "Park": [("Home", 5), ("School", 4)],
    "School": [("Home", 12), ("Park", 4), ("Library", 8)],
    "Library": [("School", 8)],
}
print("Roads from Home:", city_map["Home"])
```

---

## "Wait, What About...?"

**Wait — why does a Python `list` let me `.append()` forever if arrays are fixed-size strips of RAM?**  
Smart question! Python's `list` is a **dynamic array**: under the hood it reserves a bit of extra spare space at the end. When that fills up, Python allocates a new strip roughly double the size, copies the items over, and frees the old strip. Because doublings happen rarely, appending is *still* lightning fast on average!

**Wait — if Hash Maps are so fast for lookups, why do we still bother with Binary Search Trees?**  
Because Hash Maps scramble keys into random-looking buckets! A Hash Map is awesome for *"What is Ryan's exact score?"*, but terrible for *"Give me all players whose scores are between 8,000 and 9,500 in sorted order."* Balanced Trees keep everything sorted, making **range queries** effortless!

**Wait — is a Tree just a special kind of Graph?**  
YES! A tree is simply a connected graph with **no cycles** (no loops) and one designated root node. Understanding that trees are clean, loop-free graphs makes graph algorithms way easier to learn!

---

## Quick Cheat Sheet: "Which Container Do I Pick?"

| What You Need Most | Best Data Structure | Classic Real-World Use |
| :--- | :--- | :--- |
| Fast lookup by numbered position (`[i]`) | **Array / Dynamic List** | Pixels in an image, inventory slots |
| Fast insert/delete at ends without shifting | **Linked List / Deque** | Music playlist queue, browser history links |
| Always undo / grab the *most recent* item | **Stack (LIFO)** | `Ctrl+Z` Undo, function call stack |
| Process items fairly in arrival order | **Queue (FIFO)** | Game matchmaking, print spooler |
| Instant lookup by name/ID (`key → value`) | **Hash Map (Dictionary)** | User profiles, caching, word counters |
| Keep items sorted + fast range searches | **Balanced Binary Search Tree** | Database indexes, leaderboards |
| Always grab the #1 smallest/largest item fast | **Heap (Priority Queue)** | Task schedulers, GPS shortest-path search |
| Model arbitrary networks & pathways | **Graph** | Road maps, social networks, the World Wide Web |

---

## 3-Question Self-Check

**1. You are coding a drawing app and need an Undo (`Ctrl+Z`) button that reverses brushstrokes from newest back to oldest. Which data structure fits naturally, and why?**
<details>
<summary>Show Answer</summary>

A **Stack (LIFO — Last-In, First-Out)**! Every new brushstroke is pushed onto the top, and clicking Undo simply pops the very last stroke added.

</details>

**2. In a Binary Search Tree with root `50`, where must the number `35` live — somewhere in the left subtree or the right subtree?**
<details>
<summary>Show Answer</summary>

In the **left subtree**, because every value smaller than a node (`35 < 50`) always goes to the left!

</details>

**3. You have 500,000 user accounts and need to instantly look up a user's profile given their username `"ryan_dev"`. Would you store them in an unsorted Array or a Hash Map?**
<details>
<summary>Show Answer</summary>

A **Hash Map (Dictionary)**! An unsorted array would force you to scan up to 500,000 slots one by one, whereas a Hash Map hashes `"ryan_dev"` straight to its storage bucket in ~1 step!

</details>

---

[← Prev: Programming Languages and Core Concepts](./01-programming-languages-and-core-concepts.md) | [Home](../README.md) | [Next: Algorithms and Big-O Intuition →](./03-algorithms-and-big-o-intuition.md)
