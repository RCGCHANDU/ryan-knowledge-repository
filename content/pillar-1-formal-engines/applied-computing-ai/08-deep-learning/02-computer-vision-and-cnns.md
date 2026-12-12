# Computer Vision and CNNs

**Estimated read time:** 12–15 minutes  
**Prerequisites:** [Neural Networks and Backpropagation](01-neural-networks-and-backpropagation.md) and [Electricity, Binary, and Data](../01-inside-the-machine/01-electricity-binary-and-data.md)

**What You'll Unlock:**
- How computers actually "see" a photo as a giant 3D grid of brightness numbers.
- How **Convolutional Neural Networks (CNNs)** slide mini pattern-detectors across an image to spot edges, shapes, and whole objects.
- The difference between **classification**, **object detection**, **segmentation**, and modern **Vision Transformers (ViTs)**.

---

## The 30-Second Big Picture

When you glance at a photo of a skateboarder, your brain instantly spots the person, the board, and the wheels. A computer, however, sees **no objects at all** — it only sees millions of brightness numbers packed into a grid of pixels.

If you wired every single pixel of a 1,000-by-1,000 photo into a regular fully connected neural network, the very first layer would need billions of weights and would forget which pixels were next to each other. **Convolutional Neural Networks (CNNs)** solve this brilliantly by sliding small, reusable magnifying-glass pattern detectors (called **filters** or **kernels**) across the whole grid.

Early layers spot tiny strokes like horizontal edges and bright corners. Middle layers combine those edges into textures, wheels, or eyes. Deep layers combine those parts into full objects — unlocking everything from phone face-unlock to medical scan helpers and self-driving perception!

---

## The Everyday Analogy

Imagine hunting for a specific cartoon character on a giant *Where's Waldo?* poster using a tiny **square cardboard cutout** that only lets you see a small patch at a time.

You hold your cutout at the top-left corner, ask *"Does this patch match a red-and-white stripe?"*, write down a match score on a sticky-note map, and slide the cutout one step to the right. You scan row by row across the entire poster.

Notice two superpowers of that cardboard cutout:
1. **Reuse (Weight Sharing):** You don't need a separate "top-left stripe detector" and "bottom-right stripe detector." The *same* small stripe detector works anywhere on the poster!
2. **Zooming Out (Pooling):** Once you have a sticky-note map of where stripes appeared, you can summarize each 2x2 neighborhood by keeping its strongest score — shrinking the map while remembering roughly where the stripes live.

Stack a few rounds of *"scan with specialized cutouts -> summarize -> scan again for bigger parts,"* and your poster scanner can find Waldo no matter where he hides!

---

## Step-by-Step Deep Dive

### 1. How a Computer Sees a Picture

Every digital picture is built from tiny colored dots called **pixels** (short for *picture elements*).

- A **grayscale** (black-and-white) photo is a 2D table of numbers from `0` (pure black) to `255` (pure white). For example, a `28 x 28` handwritten digit has `784` brightness numbers.
- A **color** photo stacks **three** 2D tables on top of each other: one for **Red**, one for **Green**, and one for **Blue** (**RGB**). So a `256 x 256` color photo is a 3D box (called a **tensor**) of shape `256 x 256 x 3 = 196,608` numbers!

Why does a plain neural network from Chapter 1 struggle here? First, flattening a 3D picture into one super-long 1D list destroys neighborhood clues — pixels directly above and below each other get pushed far apart. Second, if a cat moves 10 pixels to the right, a flattened network thinks it is seeing a totally brand-new pattern!

---

### 2. Convolution: The Sliding Pattern Detector

A **convolution** is just a fancy name for sliding a tiny grid of weights — called a **filter** or **kernel** (often `3 x 3`) — across an image grid, multiplying matching cells, and adding them up.

Let's do a **concrete worked example**! Suppose we have a tiny `4 x 4` grayscale patch where the left half is bright (`10`) and the right half is dark (`0`) — a crisp **vertical edge**:

```text
Image Patch (4x4):         Vertical-Edge Filter (3x3):
10  10   0   0              +1   0  -1
10  10   0   0              +1   0  -1
10  10   0   0              +1   0  -1
10  10   0   0
```

Place the `3 x 3` filter over the **top-left `3 x 3` corner** of the image and multiply cell-by-cell:

```text
Row 1: (10 * +1) + (10 * 0) + (0 * -1) = 10
Row 2: (10 * +1) + (10 * 0) + (0 * -1) = 10
Row 3: (10 * +1) + (10 * 0) + (0 * -1) = 10
Total score = 10 + 10 + 10 = 30  (Strong vertical edge!)
```

Now slide the same filter one column to the right (columns 2–4):
- Left column has `10`s (`+30`), middle has `0`s (`0`), right has `0`s (`0`), so score = `30` again!
- What if the filter slid onto a flat white wall (all `10`s)? Then `+30 + 0 - 30 = 0` — no edge detected!

When you record the filter's score at every position, you get a brand-new grid called a **feature map** — basically a glowing heatmap showing *where* that specific pattern showed up in the photo.

Two quick helper settings control how the filter slides:
- **Stride:** How many pixels the filter jumps each step (stride `1` moves one pixel at a time; stride `2` skips every other spot to shrink the output faster).
- **Padding:** Adding a thin border of zeros around the outside of the image so border pixels get scanned just as thoroughly as center pixels.

Best of all: **humans do NOT hand-write those filters!** Just like weights in Chapter 1, backpropagation automatically *learns* the exact filter numbers that help solve the task!

---

### 3. Pooling and the Visual Hierarchy

Right after convolution and a **ReLU** activation (which zeroes out negative non-matches), CNNs often apply **pooling** — a shrinking step that keeps the big picture while cutting compute cost.

The most common type is **Max Pooling** (usually `2 x 2` with stride `2`): look at each tiny `2 x 2` square in the feature map and keep ONLY the biggest number.

```text
Feature Map (4x4):          After 2x2 Max Pooling (2x2):
 1   4 |  0   2
 3   9 |  1   0      --->     9   2
-------+-------               5   8
 5   2 |  8   3
 0   1 |  4   6
```

Why is Max Pooling clever? It shrinks the grid by `4x` (making deeper layers much faster) AND gives the network **slight shift tolerance**: whether an edge was at pixel `(1, 1)` or `(1, 2)`, the pooled output still says *"Yep, strong edge (`9`) in this neighborhood!"*

Now zoom out and watch what happens when we stack several Conv + ReLU + Pool blocks in a row:

```mermaid
flowchart LR
    A["Input Image (RGB Grid)"] --> B["Conv + ReLU 1 (Edges and Colors)"]
    B --> C["Max Pool 1 (Shrink Map)"]
    C --> D["Conv + ReLU 2 (Corners and Textures)"]
    D --> E["Max Pool 2 (Shrink Map)"]
    E --> F["Conv + ReLU 3 (Eyes, Ears, Wheels)"]
    F --> G["Classifier Head (Softmax Probabilities)"]
```

Notice how naturally the hierarchy emerges: tiny `3 x 3` filters in Layer 1 see only 3 pixels across, but after pooling, a `3 x 3` filter in Layer 3 is combining patterns from a huge region of the original picture!

---

### 4. Four Big Jobs in Computer Vision (Plus Vision Transformers!)

Once a neural network can extract rich visual features, engineers attach different output heads to solve four distinct real-world problems:

1. **Image Classification ("What is the main thing in this photo?"):** Outputs a single label like `"golden retriever (96%)"`.
2. **Object Detection ("What is here, AND where is each one?"):** Draws a **bounding box** (a rectangle defined by `(x, y, width, height)`) around every object plus its class label — like spotting 3 cars, 2 cyclists, and 1 stop sign at the same time (famous architectures include **YOLO**, short for *You Only Look Once*).
3. **Image Segmentation ("Color every single pixel by what it belongs to!"):** Goes beyond boxes to trace exact outlines pixel by pixel. **Semantic segmentation** paints all "road" pixels one color and all "car" pixels another; **instance segmentation** separates *Car #1* from *Car #2*.
4. **Vision Transformers (ViTs — The Modern Challenger!):** For a decade, CNNs ruled computer vision. Then in 2020, researchers asked: *"What if we chop an image into square puzzle tiles (say `16 x 16` patches), line those patches up like words in a sentence, and feed them into a **Transformer**?"* That idea — the **Vision Transformer (ViT)** — lets a patch in the top-left corner communicate directly with a patch in the bottom-right corner on the very first layer! Today, both modern CNNs and ViTs power state-of-the-art vision AI.

---

## Tiny Code / Hands-On Peek

Let's run a real `3 x 3` vertical-edge convolution and `2 x 2` max pooling from scratch in pure Python — zero libraries needed!

```python
# A tiny 4x4 grayscale image: bright left side (10), dark right side (0)
image = [
    [10, 10, 0, 0],
    [10, 10, 0, 0],
    [10, 10, 0, 0],
    [10, 10, 0, 0],
]

# A 3x3 vertical-edge detector filter (kernel)
edge_filter = [
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1],
]


def convolve_2d(grid, kernel):
    out_h = len(grid) - len(kernel) + 1
    out_w = len(grid[0]) - len(kernel[0]) + 1
    feature_map = []
    for r in range(out_h):
        row_scores = []
        for c in range(out_w):
            score = 0
            for kr in range(len(kernel)):
                for kc in range(len(kernel[0])):
                    score += grid[r + kr][c + kc] * kernel[kr][kc]
            # Apply ReLU activation: keep only positive matches
            row_scores.append(max(0, score))
        feature_map.append(row_scores)
    return feature_map


def max_pool_2x2(grid):
    # Shrinks a 2x2 feature map down to its single strongest match
    return max(grid[0][0], grid[0][1], grid[1][0], grid[1][1])


fmap = convolve_2d(image, edge_filter)
print("Feature map after Conv + ReLU:", fmap)
print("Strongest edge score after 2x2 Max Pool:", max_pool_2x2(fmap))
```

Try tweaking `image` in your head (or in Python!) so the entire grid is `[10, 10, 10, 10]` — watch the edge feature map drop straight to `0`! You can also explore RGB pixels interactively in the [Interactive Learning Portal](../portal/index.html).

---

## "Wait, What About...?"

**1. "Can you fool a computer vision model with tiny invisible pixel tweaks?"**  
Yes! These tricks are called **adversarial examples** — carefully calculated changes to pixel values so subtle a human eye cannot even see them, yet they can nudge a CNN into calling a panda a "gibbon" with 99% confidence! Why? Because neural nets sometimes rely on fragile high-frequency pixel textures humans ignore. Studying adversarial attacks is a huge part of making safety-critical vision (like self-driving cars) much tougher.

**2. "Do I need millions of photos to train my own image classifier?"**  
Luckily, no! Thanks to **Transfer Learning**, you can download a vision model that has *already* trained on millions of photos (so its early layers already know how to spot edges, fur, grass, and shapes!), freeze those early layers, and retrain just the final layers on 100 photos of your own custom dataset — like sorting Lego bricks or spotting your own pet!

**3. "Are CNNs obsolete now that Vision Transformers (ViTs) exist?"**  
Not at all! Vision Transformers often win when trained on giant datasets (tens of millions of images) because they have fewer built-in assumptions. On smaller datasets, phones, drones, and tiny microcontrollers, CNNs (and hybrid CNN-Transformer models) are still super fast, memory-efficient, and accurate!

---

## Quick Cheat Sheet

- **Image as Tensor:** Grayscale = `Height x Width`; RGB color = `Height x Width x 3`.
- **Convolution (Filter/Kernel):** Sliding a small weight grid over an image to compute a **feature map** of where a pattern appears.
- **Weight Sharing:** Reusing the same filter across the entire image drastically cuts weights and detects a pattern anywhere it moves.
- **Stride & Padding:** Stride sets step size; padding adds border zeros so edges don't get skipped.
- **Max Pooling:** Summarizes each small patch by its largest value, shrinking the map and adding slight shift tolerance.
- **Vision Tasks:** **Classification** (one label) -> **Object Detection** (bounding boxes + labels) -> **Segmentation** (pixel-by-pixel outlines).
- **Vision Transformer (ViT):** Cuts an image into square patches and feeds them into a Transformer instead of sliding convolutions.

---

## 3-Question Self-Check

1. **Why do CNNs reuse the exact same `3 x 3` filter across every position of an image instead of learning separate weights for every pixel?**
<details><summary>Show Answer</summary>

Two huge reasons! First, **efficiency**: a `3 x 3` filter only has 9 weights instead of millions. Second, **translation awareness (generalization)**: once the filter learns to detect an eye or a wheel in one corner of a training photo, it can immediately recognize that same eye or wheel anywhere else in a brand-new photo!

</details>

2. **You are building an app for a wildlife park that needs to count how many deer are in a trail-camera photo AND draw a rectangle around each deer. Which vision task is that?**
<details><summary>Show Answer</summary>

**Object Detection!** Image classification would only say `"deer"` without counting or locating them, while segmentation would outline every individual pixel. Object detection outputs both the class label and a bounding box rectangle for each separate deer.

</details>

3. **How does a Vision Transformer (ViT) turn a 2D image into something a Transformer can read?**
<details><summary>Show Answer</summary>

It slices the 2D image into a grid of small square **patches** (like `16 x 16` pixel tiles), flattens each patch into a vector of numbers, and lines them up as a sequence — almost like turning a picture into a "sentence" of visual words!

</details>

---

**Navigation:** [Prev: Neural Networks and Backpropagation](01-neural-networks-and-backpropagation.md) | [Home](../README.md) | [Next: Sequences, Embeddings, and Language Before Transformers](03-sequences-embeddings-and-language-before-transformers.md)
