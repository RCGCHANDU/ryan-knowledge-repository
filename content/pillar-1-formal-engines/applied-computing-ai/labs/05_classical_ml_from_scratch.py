"""
Lab 05: Classical Machine Learning From Scratch (Pure Python!)
==============================================================
Welcome, Ryan!

Machine Learning isn't magic -- it's math that learns patterns directly from
examples instead of following hard-coded `if/else` rules!

In this lab, you will build THREE foundational ML tools using ZERO libraries:
  1. Linear Regression trained live via Gradient Descent (watching the error
     shrink step by step as the model finds the best-fit line!).
  2. k-Nearest Neighbors (k-NN) classifying mystery video games by genre.
  3. Model Evaluation: building a real Confusion Matrix and computing
     Accuracy, Precision, Recall, and F1-Score so you never get fooled by
     misleading stats!

Run me with:
    python labs/05_classical_ml_from_scratch.py
"""

import math
from collections import Counter


# ---------------------------------------------------------------------------
# PART 1: Linear Regression via Live Gradient Descent
# ---------------------------------------------------------------------------

def mean_squared_error(xs: list[float], ys: list[float], w: float, b: float) -> float:
    """Average squared gap between predictions (w*x + b) and true answers (y)."""
    n = len(xs)
    return sum(((w * x + b) - y) ** 2 for x, y in zip(xs, ys)) / n


def train_linear_regression(
    xs: list[float], ys: list[float], learning_rate: float = 0.02, epochs: int = 1200
) -> tuple[float, float, float, float]:
    """
    Start with a clueless guess (w=0, b=0) and walk downhill along the slope
    (gradient) of the error surface until we discover the best line!
    """
    w = 0.0  # Slope (points gained per hour practiced)
    b = 0.0  # Intercept (starting score with 0 hours)
    n = len(xs)

    initial_loss = mean_squared_error(xs, ys, w, b)
    checkpoints = {0, 1, 5, 20, 100, 300, 600, epochs}

    print(f"{'Epoch':>6} | {'Weight (w)':>10} | {'Bias (b)':>9} | {'MSE Loss':>10} | Error Bar")
    print("-" * 70)

    for epoch in range(epochs + 1):
        loss = mean_squared_error(xs, ys, w, b)
        if epoch in checkpoints:
            # Log-scaled visual bar so you can see the steady drop across orders of magnitude!
            ratio = math.log10(1.0 + loss) / math.log10(1.0 + initial_loss)
            bar_len = int(round(ratio * 24))
            bar = "#" * bar_len if bar_len > 0 else "."
            print(f"{epoch:>6} | {w:>10.3f} | {b:>9.3f} | {loss:>10.3f} | [{bar:<24}]")

        if epoch == epochs:
            break

        # Compute exact gradients (direction of steepest UPHILL slope)
        grad_w = (2.0 / n) * sum(((w * x + b) - y) * x for x, y in zip(xs, ys))
        grad_b = (2.0 / n) * sum(((w * x + b) - y) for x, y in zip(xs, ys))

        # Step DOWNHILL by subtracting learning_rate * gradient
        w -= learning_rate * grad_w
        b -= learning_rate * grad_b

    final_loss = mean_squared_error(xs, ys, w, b)
    return w, b, initial_loss, final_loss


def demo_linear_regression() -> None:
    print("=" * 70)
    print("PART 1: LINEAR REGRESSION VIA LIVE GRADIENT DESCENT")
    print("=" * 70)
    print("Dataset: Hours Practiced -> Arcade High Score (true rule ~ 12*hours + 35)\n")

    hours = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    scores = [48.0, 58.0, 72.0, 82.0, 96.0, 106.0, 120.0, 130.0]

    w, b, initial_loss, final_loss = train_linear_regression(hours, scores)
    assert final_loss < initial_loss * 0.001, "Gradient descent did not converge!"

    pred_10h = w * 10.0 + b
    print("-" * 70)
    print(f"Learned formula : score = {w:.2f} * hours + {b:.2f}")
    print(f"Loss reduction  : {initial_loss:.1f} -> {final_loss:.2f} (99.9%+ error eliminated!)")
    print(f"New prediction  : 10 hours of practice -> predicted score = {pred_10h:.1f} [PASS]\n")


# ---------------------------------------------------------------------------
# PART 2: k-Nearest Neighbors (k-NN) Classifier -- Game Genre Predictor!
# ---------------------------------------------------------------------------

def euclidean_distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    """Straight-line distance between two 2D points (Pythagorean theorem!)."""
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def knn_predict(
    training_data: list[tuple[str, tuple[float, float], str]],
    query_features: tuple[float, float],
    k: int = 3,
) -> tuple[str, list[tuple[float, str, str]]]:
    """
    Find the k closest known games by feature distance, then let them VOTE!
    Returns (predicted_genre, list_of_(distance, game_name, genre)).
    """
    scored = []
    for name, features, genre in training_data:
        dist = euclidean_distance(features, query_features)
        scored.append((dist, name, genre))

    scored.sort(key=lambda item: item[0])
    nearest = scored[:k]
    votes = Counter(genre for _, _, genre in nearest)
    predicted_genre = votes.most_common(1)[0][0]
    return predicted_genre, nearest


def demo_knn() -> None:
    print("=" * 70)
    print("PART 2: k-NEAREST NEIGHBORS (k-NN) VIDEO GAME GENRE CLASSIFIER")
    print("=" * 70)
    print("Features: (Action Speed 1-10, Puzzle Depth 1-10) | Using k = 3 neighbors\n")

    # (Game Name, (action_speed, puzzle_depth), Genre)
    training_games = [
        ("Turbo Dash",      (9.2, 2.0), "Action"),
        ("Laser Arena",     (8.5, 2.5), "Action"),
        ("Ninja Sprint",    (9.0, 3.0), "Action"),
        ("Rocket Brawl",    (8.0, 1.8), "Action"),
        ("Cube Logic",      (1.8, 9.0), "Puzzle"),
        ("Portal Blocks",   (2.5, 8.8), "Puzzle"),
        ("Maze Architect",  (2.0, 9.5), "Puzzle"),
        ("Tile Twist",      (3.0, 8.2), "Puzzle"),
        ("Star Empire",     (5.5, 7.5), "Strategy"),
        ("Castle Tactics",  (5.0, 8.0), "Strategy"),
        ("Fleet Commander", (6.0, 7.2), "Strategy"),
        ("Kingdom Grid",    (4.8, 7.0), "Strategy"),
    ]

    mystery_games = [
        ("Mystery Game A", (8.8, 2.2), "Action"),
        ("Mystery Game B", (2.2, 9.1), "Puzzle"),
        ("Mystery Game C", (5.4, 7.6), "Strategy"),
    ]

    for name, feats, expected_genre in mystery_games:
        pred, neighbors = knn_predict(training_games, feats, k=3)
        assert pred == expected_genre, f"Expected {expected_genre}, got {pred}"
        nb_text = ", ".join(f"{g_name} [{g_genre}, d={d:.2f}]" for d, g_name, g_genre in neighbors)
        print(f"  {name} {feats} -> Predicted: {pred:<8} [OK]")
        print(f"    3 Nearest Neighbors: {nb_text}")

    print("\nAll 3 mystery games classified accurately by k-NN! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 3: Evaluating Models Without Getting Fooled (Confusion Matrix & F1)
# ---------------------------------------------------------------------------

def evaluate_binary_classifier(
    y_true: list[int], y_pred: list[int]
) -> dict[str, float]:
    """Compute TP, FP, FN, TN, Accuracy, Precision, Recall, and F1 from scratch."""
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)

    total = len(y_true)
    accuracy = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0

    return {
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1,
    }


def demo_evaluation_metrics() -> None:
    print("=" * 70)
    print("PART 3: CONFUSION MATRIX, PRECISION, RECALL & F1-SCORE")
    print("=" * 70)
    print("Task: Spam Message Filter (1 = Spam, 0 = Safe)\n")

    # 20 test messages (8 actual spam, 12 actual safe)
    y_true = [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    y_pred = [1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    # Breakdown: TP=6, FN=2 (missed spam), FP=1 (safe msg sent to junk!), TN=11

    m = evaluate_binary_classifier(y_true, y_pred)
    assert m["tp"] == 6 and m["fp"] == 1 and m["fn"] == 2 and m["tn"] == 11

    print("  Confusion Matrix:")
    print("                          Predicted SPAM   Predicted SAFE")
    print(f"    Actual SPAM (1)     |     TP = {m['tp']:<4}   |     FN = {m['fn']:<4}")
    print(f"    Actual SAFE (0)     |     FP = {m['fp']:<4}   |     TN = {m['tn']:<4}")
    print()
    print(f"  Accuracy  = (TP + TN) / Total    = {m['accuracy'] * 100:5.1f}%")
    print(f"  Precision = TP / (TP + FP)       = {m['precision'] * 100:5.1f}%  (When it says SPAM, how often is it right?)")
    print(f"  Recall    = TP / (TP + FN)       = {m['recall'] * 100:5.1f}%  (Of all real SPAM, how much did it catch?)")
    print(f"  F1-Score  = Harmonic Mean(P, R)  = {m['f1'] * 100:5.1f}%  (Balances Precision and Recall!)")

    # Bonus: show why Accuracy alone can fool you on imbalanced data!
    imbalanced_true = [1] + [0] * 19  # Only 1 spam out of 20 messages (5% spam)
    lazy_pred = [0] * 20              # Lazy model ALWAYS guesses "Safe"!
    lazy = evaluate_binary_classifier(imbalanced_true, lazy_pred)
    assert lazy["accuracy"] == 0.95 and lazy["recall"] == 0.0

    print("\n  WATCH OUT -- The Accuracy Trap:")
    print(
        f"    On 95% safe data, a lazy model that ALWAYS says 'Safe' scores "
        f"{lazy['accuracy'] * 100:.0f}% Accuracy..."
    )
    print(
        f"    ...yet its Recall is {lazy['recall'] * 100:.0f}% and F1 is {lazy['f1'] * 100:.0f}%! "
        "It caught ZERO spam! [PASS]"
    )
    print("\nTRY TWEAKING THIS:")
    print("  1. In Part 1, try setting learning_rate = 0.05 -- watch Gradient Descent overshoot!")
    print("  2. In Part 2, test a hybrid game at (5.5, 5.5) and try k=1 vs k=5.")


if __name__ == "__main__":
    demo_linear_regression()
    demo_knn()
    demo_evaluation_metrics()
