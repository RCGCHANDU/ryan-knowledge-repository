# Supervised Learning: Predicting Numbers & Categories

> **Part 7, Chapter 2** | **Estimated read time:** 15 min
> **Prerequisites:** [How Machines Learn from Data](./01-how-machines-learn-from-data.md) and [Friendly Math for AI](../06-ai-and-math-intuition/02-friendly-math-for-ai.md)
> **What You'll Unlock:**
> - Distinguish **Regression** (predicting numbers) from **Classification** (predicting categories).
> - Master the 6 superstar classical ML models: **Linear Regression**, **Logistic Regression**, **k-NN**, **Decision Trees**, **Random Forests / Gradient Boosting**, and **SVMs**.
> - Know which model to pick first when you face a real spreadsheet or prediction problem.

---

## The 30-Second Big Picture

**Supervised Learning** — *training a model on examples that already come with the right answers (labels)* — is the workhorse behind most practical AI today.

Every Supervised Learning problem boils down to one of two questions:
1. **Regression:** *"How much?"* or *"How many?"* — predicting a **continuous number** (like `$24.50`, `88.4°F`, or `17 minutes` until your pizza arrives).
2. **Classification:** *"Which bucket?"* — predicting a **discrete category** (like `Spam` vs. `Not Spam`, or `Action` vs. `Puzzle` vs. `Sports` game).

Different models draw different shapes through data to answer those two questions. Let's meet the six legends!

---

## The Everyday Analogy

Imagine six different detectives trying to guess whether a mystery video game will be a hit (or what genre it belongs to):

- **Linear Regression** stretches a **straight ruler** right through the middle of the past sales points.
- **Logistic Regression** uses a smooth **confidence meter (0% to 100%)** to call `"Hit"` or `"Flop"`.
- **k-Nearest Neighbors (k-NN)** looks at the **3 most similar games** ever made and takes a majority vote.
- **Decision Tree** plays **"20 Questions"** (`"Is it multiplayer? -> Does it have a story mode?"`).
- **Random Forest & Gradient Boosting** assemble a **council of 100 trees** so the crowd outsmarts any single tree.
- **Support Vector Machine (SVM)** paints the **widest possible highway** cleanly separating Hits from Flops!

---

## Step-by-Step Deep Dive

### 1. Linear Regression (Fitting the Best Straight Line)

**Linear Regression** predicts a number by fitting a straight line (or flat plane for multiple features) through data points so the total squared error is as tiny as possible.

Suppose you run a weekend lemonade stand and notice that hotter days sell more cups. Your model learns:

$$\hat{y} = w \cdot x + b$$

Every symbol decoded:
- `ŷ` (pronounced *"y-hat"*): The model's **predicted value** (cups of lemonade sold).
- `x`: The **input feature** (outside temperature in °F).
- `w`: The **weight (slope)** — how many *extra* cups you sell for each `+1°F` warmer.
- `b`: The **bias (y-intercept)** — the starting offset that shifts the line up or down.

Concrete numbers: Suppose Gradient Descent finds `w = 2` and `b = -100`.
- On a `75°F` day: `ŷ = 2 * 75 - 100 = 50` cups!
- On an `85°F` day: `ŷ = 2 * 85 - 100 = 70` cups!

**Best for:** Fast, super-interpretable number predictions when trends are roughly straight.

---

### 2. Logistic Regression (Turning Scores into Probabilities)

Watch out for the most confusingly named algorithm in AI: despite having "Regression" in its name, **Logistic Regression is a CLASSIFICATION algorithm!**

Why can't we just use Linear Regression to predict `0 = Not Spam` vs. `1 = Spam`? Because a straight line shoots off to `+500` or `-200`, which makes no sense as a probability!

Logistic Regression solves this brilliantly: it computes a regular linear score `z = w * x + b`, then squishes `z` through the S-shaped **Sigmoid function** so the output is **always cleanly between `0` and `1`**:

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

Every symbol decoded:
- `σ(z)` (Greek *"sigma"*): The output **probability** (between `0.0` and `1.0`).
- `z`: The raw linear score (`w * x + b`).
- `e`: **Euler's number** (a special math constant `≈ 2.718`).

Look at concrete numbers to feel the S-curve magic:
- If `z = 0` (totally neutral): `1 / (1 + e^0) = 1 / (1 + 1) = 0.50` (**50% chance** — right on the fence!).
- If `z = +3` (strong positive clues): `1 / (1 + 2.718^-3) ≈ 1 / (1 + 0.05) ≈ 0.95` (**95% chance -> Predict YES!**).
- If `z = -3` (strong negative clues): `1 / (1 + 2.718^3) ≈ 1 / (1 + 20.1) ≈ 0.05` (**5% chance -> Predict NO!**).

If probability `>= 0.50`, predict Class `1`; otherwise Class `0`. Clean, fast, and gives you a true confidence percentage!

---

### 3. k-Nearest Neighbors — k-NN ("Ask Your Closest Neighbors")

**k-Nearest Neighbors (k-NN)** is wonderfully lazy: during "training," it literally just memorizes the dataset! When a brand-new point arrives, it measures the distance to every stored point, picks the **`k` closest neighbors**, and lets them vote!

Concrete numerical walkthrough! Suppose we rate video games on two stats `[Action_Pace, Puzzle_Depth]` (each from 1 to 10):
- Game A: `[9, 2]` -> **Action**
- Game B: `[8, 3]` -> **Action**
- Game C: `[2, 9]` -> **Puzzle**
- Game D: `[3, 8]` -> **Puzzle**
- Game E: `[6, 6]` -> **Puzzle**

Now a mystery game arrives at **`[7, 3]`**! Let's compute straight-line **Euclidean distance** ($\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$) to each known game:
- To Game B `[8, 3]`: $\sqrt{(7-8)^2 + (3-3)^2} = \sqrt{1} = \mathbf{1.0}$ (Action)
- To Game A `[9, 2]`: $\sqrt{(7-9)^2 + (3-2)^2} = \sqrt{4 + 1} = \sqrt{5} \approx \mathbf{2.24}$ (Action)
- To Game E `[6, 6]`: $\sqrt{(7-6)^2 + (3-6)^2} = \sqrt{1 + 9} = \sqrt{10} \approx \mathbf{3.16}$ (Puzzle)
- To Game D `[3, 8]`: $\sqrt{16 + 25} \approx 6.40$ (Puzzle)
- To Game C `[2, 9]`: $\sqrt{25 + 36} \approx 7.81$ (Puzzle)

With **`k = 3`** (picking an odd `k` avoids ties!), the 3 closest neighbors are **B (Action), A (Action), and E (Puzzle)**. Vote: **2 Action vs. 1 Puzzle -> Predicted genre: Action!**

*(Pro tip: Always scale features to similar ranges before using k-NN! If Feature 1 is `price` in dollars `[0..1000]` and Feature 2 is `rating` `[1..5]`, price differences would completely drown out ratings in the distance formula!)*

---

### 4. Decision Trees ("20 Questions")

A **Decision Tree** classifies (or predicts numbers for) data by asking a flowchart of crisp `Yes / No` questions on one feature at a time:

```mermaid
flowchart TD
    Q1{"Is it raining?"}
    Q1 -->|"Yes"| A1["Play Indoor Board Games"]
    Q1 -->|"No"| Q2{"Temperature above 65 F?"}
    Q2 -->|"Yes"| A2["Play Soccer Outside"]
    Q2 -->|"No"| Q3{"Is it windy?"}
    Q3 -->|"Yes"| A3["Play Indoor Board Games"]
    Q3 -->|"No"| A4["Play Soccer Outside"]
```

How does the computer pick which question to ask at the top? It tests possible splits and picks the one that creates the **purest (least mixed-up) groups** — measured mathematically by scores called **Gini Impurity** or **Entropy**. If one split puts 100% Soccer days on the right and 100% Indoor days on the left, its impurity drops straight to `0`!

Decision trees are super easy for humans to read and explain — **but a single deep tree easily overfits** by asking weirdly specific questions like *"Is Tuesday AND temperature = 71.3°F?"*

---

### 5. Random Forests & Gradient Boosting ("Wisdom of a Crowd of Trees")

How do you fix a single overfit Decision Tree? Build an **Ensemble** — *a team of many trees working together!* Two legendary ensemble styles dominate real-world ML:

#### A. Random Forest (Parallel Voting — "Bagging")
Grow **100 independent Decision Trees**, giving each tree:
1. A slightly different random sample of the training rows, AND
2. Only a random subset of features to consider at each question!

When a new item arrives, all 100 trees vote (or average their number predictions). Any single tree's silly mistake gets outvoted by the crowd!

#### B. Gradient Boosting (Sequential Teamwork — XGBoost / LightGBM)
Instead of growing trees independently, **Gradient Boosting** builds trees **one after another**, where each new tree specifically fixes the **remaining mistakes (residuals)** of all previous trees!

Watch a tiny 2-tree numerical example predicting a game's rating (true rating = **`85`**):
- **Tree 1** makes a rough first guess: `70`. Mistake left over = `85 - 70 = +15`.
- **Tree 2** is trained to predict that leftover mistake! It predicts `+12`.
- **Combined prediction** = `70 + 12 = 82`! (Only `3` points off!)
- **Tree 3** studies the remaining `+3` mistake, nudging the team even closer!

**Fun fact:** Even in the era of giant Deep Learning models, **Gradient Boosted Trees (like XGBoost and LightGBM)** are *still* the #1 winning champion for structured spreadsheet (tabular) data!

---

### 6. Support Vector Machines — SVMs ("The Widest Road")

Imagine blue dots and red dots scattered on a piece of paper. You could draw *dozens* of straight lines that separate the blues from the reds — some passing dangerously close to a red dot!

A **Support Vector Machine (SVM)** asks a smarter question: *"What is the **widest possible road (margin)** I can pave between the two neighborhoods without hitting a single house?"*

The boundary runs right down the center line of that widest road. The handful of dots sitting right along the curbs of the road — holding the road in place — are called **Support Vectors**. A wider margin means far fewer mistakes when brand-new points arrive near the border!

What if red dots sit in a circle *surrounded* by blue dots so no straight line on flat paper can separate them? SVMs use a gorgeous mathematical move called the **Kernel Trick**: mathematically lift the flat sheet into 3D (imagine pushing the middle red dots upward like lifting the center of a tablecloth!), slice straight across with a flat plane in 3D, and project back down into a neat circle boundary in 2D!

---

### Which Supervised Algorithm Should You Pick?

```mermaid
flowchart TD
    Start{"What are you predicting?"}
    Start -->|"A Continuous Number"| Reg["Regression"]
    Start -->|"A Category or Bucket"| Clf["Classification"]

    Reg --> R1["Need simple and explainable: Linear Regression"]
    Reg --> R2["Messy spreadsheet data: Random Forest or Gradient Boosting"]

    Clf --> C1["Fast baseline with probabilities: Logistic Regression"]
    Clf --> C2["Small clean dataset: k-NN or SVM"]
    Clf --> C3["Big tabular spreadsheet: Random Forest or Gradient Boosting"]
```

---

## Tiny Code / Hands-On Peek

Let's code our exact **k-Nearest Neighbors (k-NN)** video-game genre classifier from scratch in pure Python — zero external libraries!

```python
import math

# Labeled training games: ([Action_Pace, Puzzle_Depth], genre)
training_games = [
    ([9, 2], "Action"),
    ([8, 3], "Action"),
    ([2, 9], "Puzzle"),
    ([3, 8], "Puzzle"),
    ([6, 6], "Puzzle"),
]


def euclidean_distance(a, b):
    """Straight-line distance between two stat vectors."""
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def predict_knn(new_stats, dataset, k=3):
    # 1. Measure distance from the new game to every stored game
    distances = [
        (euclidean_distance(new_stats, stats), label)
        for stats, label in dataset
    ]
    # 2. Sort from closest to farthest and keep top k neighbors
    distances.sort(key=lambda pair: pair[0])
    nearest = distances[:k]

    # 3. Majority vote!
    votes = {}
    for dist, label in nearest:
        votes[label] = votes.get(label, 0) + 1
    winner = max(votes, key=votes.get)
    return winner, nearest


mystery_game = [7, 3]
genre, neighbors = predict_knn(mystery_game, training_games, k=3)
print(f"Mystery game {mystery_game} -> Predicted Genre: {genre}")
print("Closest 3 neighbors:", [(round(d, 2), lbl) for d, lbl in neighbors])
# Output: Mystery game [7, 3] -> Predicted Genre: Action
# Closest 3 neighbors: [(1.0, 'Action'), (2.24, 'Action'), (3.16, 'Puzzle')]
```

Want to see BOTH **Linear Regression via Gradient Descent** AND **k-Nearest Neighbors** running side-by-side on a bigger fun game dataset? Run [Lab 5: Classical ML from Scratch](../labs/05_classical_ml_from_scratch.py)!

---

## "Wait, What About...?"

### 1. "Wait — why does Logistic Regression say 'Regression' if it does Classification?"
Blame math history! Internally, it still computes a continuous regression score `z` and predicts a continuous *probability* between `0` and `1` (like `0.83`). Turning that probability into a category (`>= 0.50 -> Yes`) is the final classification step — so the historical name stuck!

### 2. "Can Decision Trees and k-NN do Regression (predicting numbers) too?"
Yes! In **k-NN Regression**, instead of taking a majority vote of the `k` nearest neighbors, you simply take the **average** of their numbers. In a **Decision Tree Regressor**, every leaf outputs the average number of the training rows that landed in that leaf!

### 3. "If Gradient Boosting is so strong on spreadsheets, why do we still need Deep Learning?"
Gradient Boosted Trees shine on neat **structured columns** (age, price, clicks, weather). They struggle with raw **unstructured data** like millions of pixels in an image, raw audio waves, or free-form English sentences — and *that* is where Deep Learning ([Part 8](../08-deep-learning/01-neural-networks-and-backpropagation.md)) takes the crown!

---

## Quick Cheat Sheet

| Algorithm | Task | Core Intuition | Superpower | Watch Out For |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Regression** | Regression | Best-fit straight line (`w*x + b`) | Fast & crystal-clear weights | Misses curved relationships |
| **Logistic Regression** | Classification | Line + Sigmoid S-curve -> `0..1` prob | Calibrated probabilities, fast baseline | Only draws flat/linear borders |
| **k-Nearest Neighbors** | Both | Vote/average of `k` closest points | Zero training math, handles curvy borders | Slow on huge data; needs feature scaling |
| **Decision Tree** | Both | Flowchart of "20 Questions" | Super easy for humans to read | Single deep tree overfits easily |
| **Random Forest** | Both | Crowd of random trees voting in parallel | Very tough against overfitting | Larger/slower than one tree |
| **Gradient Boosting** | Both | Sequential trees fixing prior errors | #1 champion on tabular/spreadsheet data | Needs careful tuning to avoid overfitting |
| **SVM** | Classification (mainly) | Widest road (margin) + Kernel Trick | Sharp boundaries on medium datasets | Slow on massive datasets |

---

## 3-Question Self-Check

**1. Classify each problem as Regression or Classification: (a) Predicting how many minutes a bus will be late, (b) Predicting whether an email is Spam, Social, or Primary.**
<details>
<summary>Show Answer</summary>

- **(a) Regression** — minutes late is a continuous number (like `4.5` minutes).
- **(b) Classification** — `Spam`, `Social`, and `Primary` are discrete categories (specifically multi-class classification).
</details>

**2. In Logistic Regression, if a data point gets a raw linear score of `z = 0`, what probability does the Sigmoid function `1 / (1 + e^(-z))` return?**
<details>
<summary>Show Answer</summary>

**`0.5` (50%)!** Because `e^0 = 1`, so `1 / (1 + 1) = 1 / 2 = 0.5`. Right on the exact decision boundary!
</details>

**3. What is the key difference between how a Random Forest builds its trees versus how Gradient Boosting builds its trees?**
<details>
<summary>Show Answer</summary>

- **Random Forest** grows many trees **independently in parallel** (each on random samples/features) and combines them by voting/averaging.
- **Gradient Boosting** grows trees **one after another in sequence**, where each new tree specifically focuses on fixing the leftover errors made by the earlier trees!
</details>

---

[Prev: How Machines Learn from Data](./01-how-machines-learn-from-data.md) | [Home](../README.md) | [Next: Unsupervised Learning & Recommenders](./03-unsupervised-learning-and-recommenders.md)
