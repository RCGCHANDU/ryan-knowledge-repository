# Complete Mathematics for Ryan

Welcome, Ryan.

Mathematics often feels intimidating from the outside—like a giant wall of strange symbols and memorized rules. In reality, all of mathematics grows out of just a handful of clear, connected ideas: counting, patterns, shapes, change, logic, and uncertainty. Every advanced topic you will ever encounter is built directly on the simpler ones beneath it.

This library is designed to take you from foundational arithmetic all the way to the frontiers of modern mathematics—**at your own pace, one calm step at a time, with zero overwhelm**.

---

## Start Here: Open the Interactive Mathematics Atlas

The easiest and most enjoyable way to explore everything is the **Interactive Mathematics Atlas**:

1. Open [atlas/index.html](atlas/index.html) directly in any web browser (Chrome, Edge, Firefox, or Safari).
2. **No installation, no terminal, and no server required**—double-clicking the file works directly via `file://`, online or offline.
3. Inside the Atlas you get:
   - **Grand Map**: A visual dependency map of all 10 volumes showing how every branch grows out of earlier ideas, plus Study Path filters and a progress tracker saved automatically in your browser.
   - **Bite-Sized Reader**: Reads **one chapter at a time**, with a **Bite-Size Stepper Mode** toggle so you can step through one section card at a time instead of staring at a long page. Hints and full solutions stay tucked inside collapsible drawers until you are ready.
   - **6 Interactive Math Labs**: Visual sandboxes for prime sieves & modular clocks, derivatives & Riemann integrals, the unit circle & Fourier waves, 2D matrix transformations & eigenvectors, Central Limit Theorem dice simulations, and logistic-map chaos & Eulerian graphs.
   - **Symbol Decoder & Instant Search**: Look up any strange math symbol or search across all 10 volumes in a heartbeat.

---

## How All of Mathematics Fits Together: The 4 Pillars

Instead of hundreds of disconnected topics, think of mathematics as **four interlocking pillars**:

| Pillar | Core Question | Volumes |
| :--- | :--- | :--- |
| **1. Foundations & Algebra** | *What are numbers, patterns, equations, and linear spaces?* | [Vol 01](curriculum/vol01-numbers-and-arithmetic.md), [Vol 02](curriculum/vol02-algebra-and-functions.md), [Vol 06](curriculum/vol06-linear-algebra.md) |
| **2. Geometry & Space** | *What are shape, distance, symmetry, and continuous structure?* | [Vol 03](curriculum/vol03-geometry-and-trigonometry.md), [Vol 09](curriculum/vol09-abstract-algebra-and-topology.md) |
| **3. Change & Analysis** | *How do quantities move, accumulate, vibrate, and evolve?* | [Vol 05](curriculum/vol05-calculus.md), [Vol 08](curriculum/vol08-multivariable-diffeq-and-analysis.md) |
| **4. Logic, Uncertainty & Frontiers** | *How do we prove truth, reason under chance, and compute?* | [Vol 04](curriculum/vol04-logic-sets-and-discrete.md), [Vol 07](curriculum/vol07-probability-and-statistics.md), [Vol 10](curriculum/vol10-foundations-and-frontiers.md) |

---

## How to Pace Yourself Without Getting Overwhelmed

- **One chapter is a complete win.** You do not need to finish a volume in a week—or even a month. Read one chapter, try a couple of exercises, and let the idea settle overnight.
- **Turn on Bite-Size Stepper Mode.** Every chapter follows the exact same 5-part rhythm: *The Big Picture*, *Step-by-Step Exploration*, *Watch Out: Common Traps*, *Try It Yourself*, and *Bridge Forward*. Step through them one card at a time whenever a page feels dense.
- **Play before memorizing.** When a formula feels abstract, open the matching **Interactive Lab** and drag the sliders until the shape or behavior clicks in your head.
- **Use hints before solutions.** Getting stuck for two minutes is where real understanding forms. Peek at the **Hint** drawer first, then check the **Step-by-Step Solution** to confirm your thinking.
- **Skip forward out of curiosity, then come back.** Curious about chaos, topology, or Gödel? Browse the *Big Picture* sections of later volumes whenever you want—the Grand Map will always tell you which earlier tools help unlock the details.

---

## The 10-Volume Library & Reference Guide

You can read any volume interactively in [atlas/index.html](atlas/index.html) or directly as Markdown below:

| # | Volume | Pillar | Direct Markdown Link |
| :---: | :--- | :--- | :--- |
| 01 | **Numbers, Arithmetic & Patterns** | Foundations & Algebra | [vol01-numbers-and-arithmetic.md](curriculum/vol01-numbers-and-arithmetic.md) |
| 02 | **Algebra & Functions** | Foundations & Algebra | [vol02-algebra-and-functions.md](curriculum/vol02-algebra-and-functions.md) |
| 03 | **Geometry & Trigonometry** | Geometry & Space | [vol03-geometry-and-trigonometry.md](curriculum/vol03-geometry-and-trigonometry.md) |
| 04 | **Logic, Proof, Sets & Discrete Math** | Logic, Uncertainty & Frontiers | [vol04-logic-sets-and-discrete.md](curriculum/vol04-logic-sets-and-discrete.md) |
| 05 | **Calculus** | Change & Analysis | [vol05-calculus.md](curriculum/vol05-calculus.md) |
| 06 | **Linear Algebra** | Foundations & Algebra | [vol06-linear-algebra.md](curriculum/vol06-linear-algebra.md) |
| 07 | **Probability, Statistics & Information** | Logic, Uncertainty & Frontiers | [vol07-probability-and-statistics.md](curriculum/vol07-probability-and-statistics.md) |
| 08 | **Multivariable, DiffEq & Analysis** | Change & Analysis | [vol08-multivariable-diffeq-and-analysis.md](curriculum/vol08-multivariable-diffeq-and-analysis.md) |
| 09 | **Abstract Algebra, Number Theory & Topology** | Geometry & Space | [vol09-abstract-algebra-and-topology.md](curriculum/vol09-abstract-algebra-and-topology.md) |
| 10 | **Foundations, Computation, Category Theory & Frontiers** | Logic, Uncertainty & Frontiers | [vol10-foundations-and-frontiers.md](curriculum/vol10-foundations-and-frontiers.md) |
| — | **Master Symbol Decoder, Glossary & Study Paths** | Reference | [glossary-and-cheatsheet.md](curriculum/glossary-and-cheatsheet.md) |

---

## Rebuilding the Atlas Bundle (Optional)

All curriculum text is pre-bundled into [atlas/content-data.js](atlas/content-data.js) so [atlas/index.html](atlas/index.html) works directly from disk with zero setup. If you ever edit or add notes to any file inside `curriculum/`, run the standard-library Python bundler to refresh the Atlas:

```bash
python scripts/build_atlas_data.py
```

The bundler script lives at [scripts/build_atlas_data.py](scripts/build_atlas_data.py) and requires only Python 3 (no external packages).
