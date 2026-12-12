# Unsupervised Learning & Recommender Systems

> **Part 7, Chapter 3** | **Estimated read time:** 13 min
> **Prerequisites:** [Friendly Math for AI](../06-ai-and-math-intuition/02-friendly-math-for-ai.md) and [Supervised Learning](./02-supervised-learning.md)
> **What You'll Unlock:**
> - Discover how **Unsupervised Learning** uncovers hidden groups and patterns with **no answer key**.
> - Understand **K-Means Clustering**, **PCA** ("casting the clearest shadow"), and **Anomaly Detection** for catching fraud and glitches.
> - Peek behind the curtain of **YouTube, Spotify, and Netflix Recommenders** (Content-Based vs. Collaborative Filtering).

---

## The 30-Second Big Picture

In Supervised Learning, a human handed the computer a neat answer key for every row. What if you dump a million unlabeled songs, customer clicks, or star telescope photos onto a computer and ask: **"Hey, what natural patterns are hiding in here?"**

Welcome to **Unsupervised Learning** — *Machine Learning where the data has features (`X`) but NO labels (`y`)*.

Instead of predicting a known answer, the model organizes chaos into natural **clusters**, compresses giant tables down to their clearest dimensions, flags bizarre **anomalies**, and powers the recommendation feeds you swipe through every day!

---

## The Everyday Analogy

Imagine dumping a giant tub of **500 unsorted LEGO bricks** onto your bedroom floor — no instruction manual, no labeled bins.

Without anyone telling you the names of the pieces, you naturally start doing Unsupervised Learning:
1. **Clustering:** You push similar bricks into neat piles — tiny red studs here, long gray beams there, wheels in a third pile.
2. **Dimensionality Reduction:** If someone asks for a quick photo of a cool 3D LEGO spaceship, you rotate it sideways under a lamp to cast the **clearest 2D shadow** on the wall instead of an unhelpful blur!
3. **Anomaly Detection:** Suddenly you spot a **metal paperclip** mixed into the plastic LEGO pile — it doesn't belong to *any* pile, so your eyes flag it instantly!

---

## Step-by-Step Deep Dive

### 1. Clustering with K-Means (Finding Natural Neighborhoods)

**Clustering** is *automatically grouping unlabeled items so items in the same group are very similar and items in different groups are different*.

The most famous clustering algorithm is **K-Means** — where `K` is simply the number of groups you want to find, and a **centroid** is the center point (average position) of each group.

```mermaid
flowchart LR
    S1["1. Drop K random centroids (flags)"] --> S2["2. Assign every dot to its nearest flag"]
    S2 --> S3["3. Move each flag to the average of its dots"]
    S3 --> Check{"Did any flag move?"}
    Check -->|Yes| S2
    Check -->|No| Done["Clusters Converged!"]
```

#### Concrete Numerical Walkthrough (`K = 2` Gamer Groups)

Suppose a game studio tracks **6 players' daily minutes played**:
`[15, 20, 25, 110, 120, 130]` (no labels!). Let's run K-Means with `K = 2`:

1. **Step 1 (Place 2 starting flags):** Suppose Flag A starts at `15` and Flag B starts at `110`.
2. **Step 2 (Assign each player to nearest flag):**
   - `15, 20, 25` are all way closer to `15` -> **Group A: `[15, 20, 25]`**.
   - `110, 120, 130` are all way closer to `110` -> **Group B: `[110, 120, 130]`**.
3. **Step 3 (Move each flag to the average of its group):**
   - New Flag A = `(15 + 20 + 25) / 3 = 60 / 3 =` **`20`**.
   - New Flag B = `(110 + 120 + 130) / 3 = 360 / 3 =` **`120`**.
4. **Step 4 (Check again):** Re-assigning dots to `20` and `120` gives the exact same two groups! Nothing moves -> **Done!**

Without ever being told what "Casual" or "Hardcore" meant, K-Means cleanly discovered both player communities!

*Wait — how do you pick `K` if you don't know how many groups exist?* Engineers use the **Elbow Method**: run K-Means for `K = 1, 2, 3, 4, 5...` and plot how tightly packed the clusters are. When the graph bends sharply like an **elbow** — meaning adding extra clusters barely tightens things anymore — that bend is your sweet-spot `K`!

---

### 2. Dimensionality Reduction & PCA ("Casting the Clearest Shadow")

Real datasets often have **50, 500, or 10,000 features** (columns) — impossible for human eyes to plot and slow for models to chew through.

**Dimensionality Reduction** means *compressing many features into just a few "super-features" while keeping almost all of the useful information*.

The superstar tool here is **PCA (Principal Component Analysis)**. Picture holding a 3D toy airplane in front of a flashlight:
- Point the nose directly at the wall -> the 2D shadow looks like a tiny flat cross. You lost almost all information about its length!
- Turn the plane sideways -> the 2D shadow reveals the nose, tail, cockpit, and wings all at once!

PCA does that exact rotation mathematically! It finds the **Principal Component 1 (PC1)** — the single tilted axis along which the data spreads out the *most* (maximum **variance** — *how wide apart the numbers spread*). Then it finds **PC2** perpendicular to PC1 capturing the second-most spread, and so on.

#### Concrete Mini Example
Suppose you measure 100 students' `height_cm` and `arm_span_cm`. Those two columns move almost in lockstep (tall kids almost always have wide arm spans!). Instead of storing 2 redundant columns, PCA draws ONE diagonal axis **"Overall Size"** that captures **~96%** of the variation — cutting data size in half with practically zero loss!

Engineers use PCA to visualize high-dimensional data in 2D plots, speed up training, and strip away noisy redundant columns.

---

### 3. Anomaly Detection (Spotting the Odd One Out)

Sometimes you don't care about the big normal clusters — you specifically want to catch the **one weird outlier**!

**Anomaly Detection** (*also called Outlier Detection*) learns the shape of "normal behavior" from unlabeled history, then sounds an alarm whenever a brand-new point lands strangely far away.

Concrete real-world examples:
- **Credit Card Fraud:** Your normal purchases cluster around `$4–$35` in your home city during daytime. Suddenly a `$1,950` charge hits at 3:14 AM from another country -> huge distance from your normal cluster -> bank texts you *"Was this you?"* in 2 seconds!
- **Factory & Airplane Engines:** Vibration sensors hum quietly in a tight normal zone for thousands of hours. Days before a gear snaps, subtle weird spikes drift outside the normal cloud — flagging maintenance *before* anything breaks!
- **Cybersecurity:** A school server normally sends 5 MB/hour; suddenly one compromised computer uploads 10 GB at midnight -> anomaly alarm!

*(A popular classical algorithm here is **Isolation Forest**, which builds random trees and notices that weird outliers get isolated in just 1 or 2 cuts, while buried normal points take many cuts!)*

---

### 4. How YouTube, Spotify & Netflix Recommenders Work

Have you ever wondered how Spotify builds a creepy-good "Discover Weekly" playlist or how YouTube knows the exact space documentary you'll click next?

**Recommender Systems** combine two clever engines — and both rely directly on the **Vectors & Dot Products** you learned in [Chapter 6.2](../06-ai-and-math-intuition/02-friendly-math-for-ai.md)!

#### Engine 1: Content-Based Filtering (*"More like what YOU liked"*)
Every movie/song gets a feature vector (stat sheet), and your personal taste becomes a vector too!
- Suppose your taste vector for `[Sci-Fi, Comedy, Action]` is `[5, 1, 4]` (you love Sci-Fi and Action, meh on Comedy).
- Candidate Movie 1 (*Galaxy Chase*): `[1, 0, 1]` -> Dot product = `5*1 + 1*0 + 4*1 = 9` (**Strong match!**)
- Candidate Movie 2 (*Silly Bake-Off*): `[0, 1, 0]` -> Dot product = `5*0 + 1*1 + 4*0 = 1` (**Skip!**)

#### Engine 2: Collaborative Filtering (*"People like YOU also loved..."*)
Here's the magical twist: Collaborative Filtering **doesn't even need genre tags**! It builds a giant **User-Item Rating Grid** and looks for taste twins:

| Player | Minecraft | Zelda | Mario Kart | Terraria |
| :--- | :--- | :--- | :--- | :--- |
| **Ryan** | 5 stars | 5 stars | 2 stars | **???** |
| **Maya** | 5 stars | 5 stars | 2 stars | **5 stars** |
| **Leo** | 1 star | 1 star | 5 stars | 1 star |

Look at that grid: Ryan and Maya rated the first three games *identically*, while Leo has totally opposite taste! Even without knowing a single thing about *Terraria*, Collaborative Filtering spots that Maya is Ryan's taste twin and predicts **Ryan will love Terraria too!**

At huge scale (millions of users x millions of videos), companies use **Matrix Factorization** — splitting the massive sparse rating table into compact hidden taste vectors for every user and every video, then using dot products to fill in the blanks!

#### Putting Both Together: Hybrid Recommenders & The Cold-Start Problem
What happens when a brand-new user signs up with zero watch history, or a brand-new indie song gets uploaded with zero plays? Collaborative Filtering goes blind! Engineers call this the **Cold-Start Problem**.

That's why Netflix, Spotify, and YouTube run **Hybrid Recommenders**: they use **Content-Based Filtering** (plus trending items) for brand-new users and new releases, then smoothly blend in **Collaborative Filtering** as soon as clicks and ratings roll in!

---

## Tiny Code / Hands-On Peek

Let's run BOTH **K-Means Clustering** (finding our Casual vs. Hardcore gamer groups) AND a mini **Content-Based Movie Recommender** in 32 lines of pure Python!

```python
# --- PART A: 1D K-MEANS CLUSTERING (No labels!) ---
daily_minutes = [15, 20, 25, 110, 120, 130]
centroids = [15.0, 110.0]  # Starting guesses for K=2 groups

for step in range(5):
    clusters = [[], []]
    # Assign each player to the closer centroid
    for mins in daily_minutes:
        nearest = 0 if abs(mins - centroids[0]) < abs(mins - centroids[1]) else 1
        clusters[nearest].append(mins)

    # Move each centroid to the average of its cluster
    new_centroids = [sum(c) / len(c) for c in clusters]
    if new_centroids == centroids:
        print(f"K-Means converged on step {step}!")
        break
    centroids = new_centroids

print("Cluster centers (mins/day):", centroids)  # [20.0, 120.0]
print("Discovered groups:", clusters)            # [[15, 20, 25], [110, 120, 130]]

# --- PART B: CONTENT-BASED RECOMMENDER (Dot Product Matching) ---
ryans_taste = [5, 1, 4]  # [Sci-Fi, Comedy, Action]
movies = {
    "Galaxy Chase": [1, 0, 1],
    "Silly Bake-Off": [0, 1, 0],
    "Cyber Ninja": [1, 1, 1],
}

ranked = sorted(
    movies.items(),
    key=lambda item: sum(a * b for a, b in zip(ryans_taste, item[1])),
    reverse=True,
)
print("Top recommendation for Ryan:", ranked[0][0])  # Cyber Ninja (score 10!)
```

Notice how `"Cyber Ninja"` (`5*1 + 1*1 + 4*1 = 10`) slightly edges out `"Galaxy Chase"` (`9`) because it hits Sci-Fi, Action, *and* a dash of Comedy!

---

## "Wait, What About...?"

### 1. "Wait — how do you even grade an Unsupervised model if there is NO answer key?"
Great question! Since there's no label key, engineers combine two checks:
- **Math geometry scores** (like the **Silhouette Score**, which checks if dots sit super tight inside their own cluster and far away from neighboring clusters).
- **Real-world business impact** (for example, do users actually listen longer when Spotify switches to a new recommender, or do human analysts confirm the flagged anomalies are real fraud?).

### 2. "Can K-Means ever get unlucky and give weird clusters?"
Yes! Because K-Means starts by dropping `K` centroids randomly, an unlucky starting placement can split one big group in half and merge two separate groups. Real libraries fix this with **K-Means++** (*spreading starting centroids smartly far apart*) and running K-Means 10 times to keep the tightest result!

### 3. "Can Recommender Systems accidentally create 'filter bubbles'?"
Yes! If an algorithm *only* feeds you exact clones of what you already clicked, you might never discover a cool new hobby or viewpoint (and outrage-click videos can hijack your feed). Responsible engineers intentionally mix in small doses of **diversity and exploration** — which leads right into our next chapter!

---

## Quick Cheat Sheet

| Technique | Goal | How It Works | Classic Real-World Use |
| :--- | :--- | :--- | :--- |
| **K-Means Clustering** | Group unlabeled data into `K` buckets | Assign to nearest centroid -> move centroid to mean -> repeat | Customer/player segments, image color compression |
| **PCA** | Shrink many columns to fewer axes | Rotate axes to keep max spread (clearest shadow) | 2D visualization, speed-up, removing redundancy |
| **Anomaly Detection** | Catch rare weird outliers | Learn "normal" cloud; flag far-away points | Credit card fraud, broken sensors, cyberattacks |
| **Content-Based Filtering** | Recommend similar items | Dot product / cosine similarity on item feature vectors | Cold-start songs/movies, "More like this" |
| **Collaborative Filtering** | Recommend via taste twins | Find users with matching rating grids (Matrix Factorization) | Netflix, Spotify, YouTube personalized feeds |

---

## 3-Question Self-Check

**1. In K-Means clustering, suppose Group 1 currently contains the 1D points `[10, 14, 21]`. Where does Group 1's centroid move on the next step?**
<details>
<summary>Show Answer</summary>

Move the centroid to the **average (mean)** of its points:
`(10 + 14 + 21) / 3 = 45 / 3 = 15`.
</details>

**2. Why is PCA often explained as "casting the clearest 2D shadow of a 3D object"?**
<details>
<summary>Show Answer</summary>

Because PCA finds the viewing angle (tilted axes) where the data points spread out the **most** (maximum variance). Dropping the narrowest leftover axes compresses the data into fewer dimensions while preserving the overall shape and information!
</details>

**3. What is the "Cold-Start Problem" in Collaborative Filtering, and how do platforms like Spotify solve it?**
<details>
<summary>Show Answer</summary>

When a brand-new user joins (zero clicks/ratings) or a brand-new song is uploaded (zero plays), Collaborative Filtering has no rating overlaps to find "taste twins." Platforms solve this with a **Hybrid Recommender**, starting with **Content-Based Filtering** (using genres, artists, or onboarding quiz picks) until enough user history builds up!
</details>

---

[Prev: Supervised Learning](./02-supervised-learning.md) | [Home](../README.md) | [Next: Reinforcement Learning](./04-reinforcement-learning.md)
