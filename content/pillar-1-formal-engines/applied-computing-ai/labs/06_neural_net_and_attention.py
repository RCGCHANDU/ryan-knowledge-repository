"""
Lab 06: A Real Neural Network (Solving XOR) & Toy Self-Attention From Scratch!
==============================================================================
Welcome, Ryan!

Today's AI breakthroughs -- from image recognizers to Large Language Models --
stand on TWO huge ideas:
  1. Neural Networks + Backpropagation: layering simple math neurons so a
     machine can learn curved, non-linear rules (like XOR, which NO single
     straight line can ever separate!).
  2. Self-Attention (the heart of Transformers): letting every word in a
     sentence "look around" and focus on the OTHER words that clarify its
     meaning (like figuring out what the pronoun "it" refers to!).

In this lab, you will build BOTH from scratch in pure Python -- zero libraries!

Run me with:
    python labs/06_neural_net_and_attention.py
"""

import math
import random


# ---------------------------------------------------------------------------
# PART 1: A Genuine 2-2-1 Neural Network Learning XOR via Backpropagation
# ---------------------------------------------------------------------------

def sigmoid(z: float) -> float:
    """Squashes any real number smoothly into the range (0, 1)."""
    # Clamp z slightly to protect against overflow in math.exp
    z = max(-50.0, min(50.0, z))
    return 1.0 / (1.0 + math.exp(-z))


def sigmoid_derivative(activated_output: float) -> float:
    """Derivative of sigmoid(z) expressed neatly in terms of its output y: y * (1 - y)."""
    return activated_output * (1.0 - activated_output)


class TinyXORNetwork:
    """
    A 2-2-1 Neural Network:
      * 2 Input values (x1, x2)
      * 2 Hidden neurons (h0, h1) -- these let the network bend space!
      * 1 Output neuron (y_hat)
    """

    def __init__(self, seed: int = 1) -> None:
        rng = random.Random(seed)
        # Weights from 2 inputs -> 2 hidden neurons
        self.w_ih = [[rng.uniform(-1.0, 1.0) for _ in range(2)] for _ in range(2)]
        self.b_h = [rng.uniform(-1.0, 1.0) for _ in range(2)]
        # Weights from 2 hidden neurons -> 1 output neuron
        self.w_ho = [rng.uniform(-1.0, 1.0) for _ in range(2)]
        self.b_o = rng.uniform(-1.0, 1.0)

    def forward(self, x1: float, x2: float) -> tuple[list[float], float]:
        """Run inputs forward through the hidden layer and output neuron."""
        hidden = []
        for j in range(2):
            z_h = self.w_ih[j][0] * x1 + self.w_ih[j][1] * x2 + self.b_h[j]
            hidden.append(sigmoid(z_h))

        z_o = self.w_ho[0] * hidden[0] + self.w_ho[1] * hidden[1] + self.b_o
        output = sigmoid(z_o)
        return hidden, output

    def train_step(self, dataset: list[tuple[float, float, float]], lr: float = 2.0) -> float:
        """
        One full pass of Batch Backpropagation over all 4 XOR examples:
          1. Forward pass: compute predictions & MSE loss
          2. Backward pass: compute each weight's share of blame (chain rule!)
          3. Update step: nudge every weight slightly downhill
        """
        n = len(dataset)
        grad_w_ih = [[0.0, 0.0], [0.0, 0.0]]
        grad_b_h = [0.0, 0.0]
        grad_w_ho = [0.0, 0.0]
        grad_b_o = 0.0
        total_sq_error = 0.0

        for x1, x2, target in dataset:
            hidden, out = self.forward(x1, x2)
            error = out - target
            total_sq_error += error * error

            # Output neuron delta: d(0.5*(out-target)^2)/d(z_o)
            delta_o = error * sigmoid_derivative(out)
            grad_b_o += delta_o
            for j in range(2):
                grad_w_ho[j] += delta_o * hidden[j]

            # Propagate error backwards into the 2 hidden neurons!
            for j in range(2):
                delta_h = (delta_o * self.w_ho[j]) * sigmoid_derivative(hidden[j])
                grad_b_h[j] += delta_h
                grad_w_ih[j][0] += delta_h * x1
                grad_w_ih[j][1] += delta_h * x2

        # Apply average gradient updates
        self.b_o -= lr * (grad_b_o / n)
        for j in range(2):
            self.w_ho[j] -= lr * (grad_w_ho[j] / n)
            self.b_h[j] -= lr * (grad_b_h[j] / n)
            self.w_ih[j][0] -= lr * (grad_w_ih[j][0] / n)
            self.w_ih[j][1] -= lr * (grad_w_ih[j][1] / n)

        return total_sq_error / n  # Mean Squared Error (MSE)


def demo_xor_neural_net() -> None:
    print("=" * 72)
    print("PART 1: 2-2-1 NEURAL NETWORK LEARNING XOR VIA BACKPROPAGATION")
    print("=" * 72)
    print("XOR outputs 1 when inputs are DIFFERENT, and 0 when they are the SAME.")
    print("No single straight line can solve XOR -- watch 2 hidden neurons learn it!\n")

    xor_data = [
        (0.0, 0.0, 0.0),
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
    ]

    net = TinyXORNetwork(seed=1)
    epochs = 5000
    milestones = {0, 500, 1000, 2000, 3000, 4000, epochs}

    print(f"{'Epoch':>6} | {'MSE Loss':>10} | Loss Curve")
    print("-" * 72)

    initial_loss = 0.0
    final_loss = 0.0

    for epoch in range(epochs + 1):
        loss = net.train_step(xor_data, lr=2.0)
        if epoch == 0:
            initial_loss = loss
        if epoch in milestones:
            bar_len = int(min(1.0, loss / 0.26) * 32)
            bar = "#" * bar_len if bar_len > 0 else "."
            print(f"{epoch:>6} | {loss:>10.5f} | [{bar:<32}]")
        final_loss = loss

    print("-" * 72)
    print("\nFinal XOR Predictions After Training:")
    print(f"  {'Input (x1, x2)':<16} | {'Target':<7} | {'Network Output':<15} | {'Rounded':<7} | Check")
    print("  " + "-" * 62)

    for x1, x2, target in xor_data:
        _, pred = net.forward(x1, x2)
        rounded = 1 if pred >= 0.5 else 0
        assert rounded == int(target), f"XOR prediction failed for {(x1, x2)}: got {pred}"
        print(f"  ({int(x1)}, {int(x2)})           | {int(target):<7} | {pred:<15.4f} | {rounded:<7} | [OK]")

    assert initial_loss > 0.20, f"Unexpectedly low initial loss: {initial_loss}"
    assert final_loss < 0.01, f"Network did not converge cleanly (loss={final_loss})"
    print(f"\nLoss dropped from {initial_loss:.4f} -> {final_loss:.5f} (< 0.01)! All 4 XOR cases PASSED! [PASS]\n")


# ---------------------------------------------------------------------------
# PART 2: Toy Transformer Self-Attention Calculator (Scaled Dot-Product!)
# ---------------------------------------------------------------------------

def dot_product(vec_a: list[float], vec_b: list[float]) -> float:
    """Measures how strongly two meaning vectors point in the same direction."""
    return sum(a * b for a, b in zip(vec_a, vec_b))


def softmax(scores: list[float]) -> list[float]:
    """Turn raw scores into smooth probabilities that add up to exactly 1.0 (100%)."""
    max_s = max(scores)  # Subtracting max prevents huge numbers in math.exp
    exps = [math.exp(s - max_s) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def compute_self_attention(
    words: list[str],
    query_vec: list[float],
    key_vectors: dict[str, list[float]],
) -> list[tuple[str, float, float]]:
    """
    Real Scaled Dot-Product Attention formula from 'Attention Is All You Need':
        weight_i = softmax( (Q dot K_i) / sqrt(d_k) )
    Returns list of (word, scaled_score, attention_weight).
    """
    d_k = len(query_vec)
    scale = math.sqrt(d_k)

    scaled_scores = [dot_product(query_vec, key_vectors[w]) / scale for w in words]
    weights = softmax(scaled_scores)
    return list(zip(words, scaled_scores, weights))


def demo_self_attention() -> None:
    print("=" * 72)
    print("PART 2: TRANSFORMER SELF-ATTENTION -- WHAT DOES 'it' REFER TO?")
    print("=" * 72)
    print("Formula: Attention(Q, K) = softmax( (Q . K) / sqrt(d_k) )")
    print("Semantic dimensions: [living_creature, road_or_place, action, trait]\n")

    # Interpretable 4D Key vectors (what each word offers as a meaning match)
    key_vectors = {
        "The":     [0.0, 0.0, 0.0, 0.0],
        "animal":  [3.6, 0.1, 0.2, 0.4],  # Strongly a living creature!
        "didn't":  [0.0, 0.0, 0.8, 0.0],
        "cross":   [0.3, 0.4, 2.2, 0.0],
        "the":     [0.0, 0.0, 0.0, 0.0],
        "street":  [0.1, 3.6, 0.2, 0.4],  # Strongly a road / place!
        "because": [0.0, 0.0, 0.2, 0.2],
        "it":      [0.4, 0.4, 0.0, 0.3],  # Pronoun itself is neutral until context speaks
        "was":     [0.0, 0.0, 0.4, 0.2],
        "tired":   [1.6, 0.0, 0.2, 2.0],  # Fatigue relates to living creatures
        "wide":    [0.0, 1.6, 0.2, 2.0],  # Width relates to streets/roads
    }

    scenarios = [
        (
            "Sentence A (ends with 'tired')",
            ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "tired"],
            # Contextual query vector for 'it' shaped by seeing 'tired' -> searches for living creature!
            [2.4, 0.1, 0.1, 0.5],
            "animal",
        ),
        (
            "Sentence B (ends with 'wide')",
            ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "wide"],
            # Contextual query vector for 'it' shaped by seeing 'wide' -> searches for road/place!
            [0.1, 2.4, 0.1, 0.5],
            "street",
        ),
    ]

    for label, words, query_for_it, expected_top_word in scenarios:
        print(f"  {label}:")
        print(f"  \"{' '.join(words)}\"")
        print("  Query word: 'it' -> Attention weights across every word:")

        results = compute_self_attention(words, query_for_it, key_vectors)
        weight_sum = sum(w for _, _, w in results)
        assert abs(weight_sum - 1.0) < 1e-6, "Softmax weights must sum to 1.0!"

        top_word, _, top_weight = max(results, key=lambda item: item[2])
        assert top_word == expected_top_word, f"Expected top attention on '{expected_top_word}', got '{top_word}'"

        for word, score, weight in results:
            bar = "#" * int(round(weight * 36))
            marker = "  <-- TOP MATCH!" if word == top_word else ""
            print(f"    {word:<8} | score={score:5.2f} | {weight * 100:5.1f}% | {bar}{marker}")

        print(f"  Total weight = {weight_sum * 100:.1f}% | 'it' locked onto '{top_word}' ({top_weight * 100:.1f}%)!\n")

    print("Self-Attention correctly resolved 'it' in BOTH sentences! [PASS]")
    print("\nTRY TWEAKING THIS:")
    print("  1. In Part 1, try changing epochs to 500 or lr to 0.2 -- watch how speed changes.")
    print("  2. In Part 2, invent a 3rd ending ('because it was hungry' or 'because it was icy')!")


if __name__ == "__main__":
    demo_xor_neural_net()
    demo_self_attention()
