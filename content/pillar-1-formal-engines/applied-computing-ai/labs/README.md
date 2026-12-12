# Hands-On Python Mini-Labs

Welcome to the hands-on playground for **Ryan's Complete Field Guide to Applied Computing, Software Engineering & AI/ML**!

Reading about logic gates, Big-O speed, cryptography, clean code, neural networks, and self-attention is a great start -- **watching them actually work on your own computer** is what makes them stick forever.

## Zero-Setup Guarantee

Every single script in this folder uses **ONLY Python 3's built-in standard library** -- no `pip install`, no internet connection, no complicated setup, and every lab finishes in under a second!

- Want to run **all 6 labs at once** and see a verification scorecard?
  ```bash
  python run_all_labs.py
  ```
  *(Tip: add `--summary` if you only want the compact pass/fail table.)*
- Want to run **one lab at a time**? Open a terminal inside this `labs/` folder and run:
  ```bash
  python 01_binary_and_logic_gates.py
  ```
- Prefer an interactive visual playground in your web browser? Double-click [portal/index.html](../portal/index.html) or head back to the [Handbook Home](../README.md).

---

## Lab Directory

| # | Script | What You Build & Prove | Companion Chapters |
|---|---|---|---|
| 01 | [01_binary_and_logic_gates.py](./01_binary_and_logic_gates.py) | Encode text to 8-bit binary, build `NOT`/`AND`/`OR`/`XOR` purely from `NAND`, and wire a working **4-bit binary adder** verified across all 256 possible sums! | [Electricity, Binary & Data](../01-inside-the-machine/01-electricity-binary-and-data.md), [Logic Gates](../01-inside-the-machine/02-logic-gates-and-boolean-magic.md) |
| 02 | [02_algorithms_race.py](./02_algorithms_race.py) | Race **Linear Search vs. Binary Search** and **Bubble Sort vs. Merge Sort** on growing list sizes, printing exact step counts so Big-O clicks visually. | [Algorithms & Big-O](../02-programming-and-algorithms/03-algorithms-and-big-o-intuition.md) |
| 03 | [03_internet_and_crypto_toy.py](./03_internet_and_crypto_toy.py) | Simulate DNS lookup + caching, chop messages into out-of-order packets with checksums, test the **SHA-256 avalanche effect**, and run a working **toy RSA** public/private key demo! | [How the Internet Works](../03-networks-data-cloud-security/01-how-the-internet-works.md), [Cybersecurity & Crypto](../03-networks-data-cloud-security/04-cybersecurity-and-cryptography.md) |
| 04 | [04_clean_code_and_tests.py](./04_clean_code_and_tests.py) | Compare a messy monolithic Quest Tracker against a cleanly refactored modular design, then run a real **`unittest` suite** catching edge cases like empty lists. | [Clean Code & Refactoring](../04-software-engineering-core/02-clean-code-modularity-and-refactoring.md), [Testing & Debugging](../05-engineering-craft-and-devops/02-testing-debugging-and-observability.md) |
| 05 | [05_classical_ml_from_scratch.py](./05_classical_ml_from_scratch.py) | Train **Linear Regression** live via Gradient Descent, classify mystery video games with **k-Nearest Neighbors**, and compute a **Confusion Matrix, Precision, Recall & F1**. | [How Machines Learn](../07-classical-machine-learning/01-how-machines-learn-from-data.md), [Evaluating Models](../07-classical-machine-learning/05-evaluating-models-without-getting-fooled.md) |
| 06 | [06_neural_net_and_attention.py](./06_neural_net_and_attention.py) | Train a genuine **2-2-1 Neural Network** with backpropagation from scratch to solve XOR, plus run a **Scaled Dot-Product Self-Attention** calculator resolving `"it"` in context! | [Neural Networks & Backprop](../08-deep-learning/01-neural-networks-and-backpropagation.md), [Transformers & Self-Attention](../09-modern-ai-llms-agents/01-transformers-and-self-attention.md) |
| All | [run_all_labs.py](./run_all_labs.py) | Runs every lab in order via `subprocess`, confirms exit code `0`, and prints a timing scorecard. | -- |

---

## What You Will See & "Try Tweaking This!" Challenges

Real engineers learn fastest by poking at working code, breaking it on purpose, and seeing what happens. Try these mini-experiments after running each lab!

### Lab 01: Binary, Logic Gates & 4-Bit Adder
- **What you will see:** Your name broken down into powers of 2 (`64 + 16 + 2 = 82` for `'R'`), full truth tables built exclusively from `nand_gate()`, and all `256/256` possible 4-bit additions passing with zero Python `+` operators inside the adder circuit.
- **Try tweaking this:**
  1. Change `message = "RYAN!"` in `demo_text_to_binary()` to your own favorite quote or gaming handle.
  2. Upgrade `add_4bit_with_gates()` into an **8-bit adder** (change `range(4)` to `range(8)`) so it adds any two numbers from `0` to `255`!
  3. Build a `nor_gate(a, b)` using ONLY `nand_gate()` calls.

### Lab 02: The Algorithms Race
- **What you will see:** On `100,000` sorted items, Linear Search takes `99,999` steps while Binary Search takes just `16` steps (**over 6,000x faster!**). On `2,000` shuffled numbers, Bubble Sort takes ~`2,000,000` comparisons while Merge Sort takes ~`19,000` (**over 100x fewer comparisons!**).
- **Try tweaking this:**
  1. Add `1_000_000` to the Search Race list sizes -- predict how many extra steps Binary Search will need before you run it! *(Hint: only about 3-4 more steps!)*
  2. Feed an **already sorted** list into the Sort Race and watch Bubble Sort's early-exit trick suddenly beat Merge Sort on sorted input.

### Lab 03: Internet Packets, SHA-256 & Toy RSA
- **What you will see:** Step-by-step DNS lookup turning domain names into IP addresses (plus a fast cache hit!), 6 packets arriving in scrambled order and reassembling cleanly (while catching a corrupted packet!), ~50% of SHA-256's 256 bits flipping from changing `'!'` to `'?'`, and an encrypted secret unlocking cleanly with RSA math.
- **Try tweaking this:**
  1. Change `secret_message = "HI RYAN!"` to your own message in `demo_toy_rsa()`.
  2. Try decrypting with `d + 1` instead of `d` -- observe how the wrong private key turns the message into total nonsense.
  3. Add a new website entry into `MiniDNSResolver` and resolve it twice!

### Lab 04: Clean Code & Automated Unit Tests
- **What you will see:** Side-by-side output from a tangled monolithic function versus a clean modular Quest Tracker dashboard, followed by 7 automated `unittest` checks running and passing with `OK`.
- **Try tweaking this:**
  1. Change `URGENT_DAYS_THRESHOLD` from `2` to `3` and run the script -- watch `test_urgency_boundary_conditions` immediately catch the behavior change!
  2. Add a new pure function `xp_by_subject(quests)` that groups earned XP by subject, and add a new `test_xp_by_subject` test method!

### Lab 05: Classical ML From Scratch
- **What you will see:** Gradient Descent starting completely clueless (`w = 0, b = 0`, MSE loss `> 8,000`) and shrinking the error by `99.9%+` to rediscover `score ~ 12 * hours + 35`; k-NN classifying 3 unseen games by checking their 3 closest neighbors; and a Confusion Matrix showing why a lazy model can get 95% accuracy while catching 0% of spam.
- **Try tweaking this:**
  1. Set `learning_rate = 0.05` in `train_linear_regression()` and watch what happens when the step size is too large!
  2. Invent a hybrid game like `("Mystery Hybrid", (5.5, 5.5))` in `demo_knn()` and compare its prediction with `k = 1`, `k = 3`, and `k = 7`.

### Lab 06: XOR Neural Network & Toy Self-Attention
- **What you will see:** A genuine 2-2-1 Neural Network reducing XOR MSE loss from `~0.25` to `< 0.005` via pure backpropagation, predicting all 4 XOR cases with 100% accuracy; then Scaled Dot-Product Self-Attention dynamically shifting `"it"`'s highest attention weight from `"animal"` (when ending in `"tired"`) to `"street"` (when ending in `"wide"`).
- **Try tweaking this:**
  1. Change `epochs` in `demo_xor_neural_net()` from `5000` to `500` or change `lr` from `2.0` to `0.2` -- see how much training time a neural network needs to break out of the flat plateau!
  2. Add a 3rd test sentence to `demo_self_attention()` (for example, `"The animal didn't cross the street because it was icy"`) with your own semantic vector!
