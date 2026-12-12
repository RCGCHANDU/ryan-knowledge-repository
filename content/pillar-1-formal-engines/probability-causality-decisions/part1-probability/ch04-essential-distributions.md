# Chapter 4: The Field Guide to Probability Distributions

> **Big Question:** Free throws in basketball, text messages arriving per hour, waiting for a bus, human heights, and guessing whether a mystery coin is biased look like completely different worlds — so why do almost all of them obey just a dozen named probability shapes?
>
> **Reading Time:** ~15 minutes
>
> **What You Need First:** Chapter 3 (discrete vs. continuous random variables, PMF, PDF, expected value, and variance).

---

## 1. Why Learn "Stories" Instead of Memorizing Formulas?

Open a university textbook to the back cover and you might see twenty intimidating probability formulas stacked like a phone book. Trying to memorize them cold is miserable — and completely unnecessary!

Every famous probability distribution exists because of **one specific, simple real-world story**:
- Flipping one coin? **Bernoulli.**
- Counting successes in 10 flips? **Binomial.**
- Counting flips *until* the first success? **Geometric.**
- Waiting in continuous time until the next random text message? **Exponential.**

Once you recognize the **story**, you know which distribution fits — and even better, you'll see that all of these distributions belong to one tightly connected **family tree**!

```mermaid
flowchart TD
    Bern["Bernoulli(p): 1 yes/no trial"] -->|"Sum of n independent trials"| Bin["Binomial(n, p): successes in n trials"]
    Bern -->|"Trials until 1st success"| Geom["Geometric(p): wait for 1st hit"]
    Geom -->|"Sum of r waits"| NegBin["Negative Binomial(r, p): wait for r-th hit"]
    Bin -->|"Draw WITHOUT replacement"| Hyper["Hypergeometric(N, K, n): marbles from jar"]
    Bin -->|"Large n, tiny p, np = lambda"| Pois["Poisson(lambda): events per fixed time/space"]
    Pois -->|"Continuous time between events"| Exp["Exponential(lambda): memoryless wait"]
    Exp -->|"Sum of r waits"| Gam["Gamma(r, lambda): wait for r-th event"]
    Norm["Normal(mu, sigma^2): bell curve of many sums"] -->|"Sum of k squared Z's"| Chi["Chi-Square(k): goodness-of-fit"]
    Gam -.->|"Special case"| Chi
    Beta["Beta(alpha, beta): beliefs about p from 0 to 1"] -.->|"Prior for p"| Bern
```

Let's walk through this field guide in bite-sized groups — **Discrete** distributions first, then **Continuous** distributions, and finally **Joint** distributions (when two variables show up together).

---

## 2. The Discrete Distributions (Counting Things)

### 2.1 Bernoulli($p$) and Binomial($n, p$): Shots Made

**The Story:**
- **Bernoulli($p$)** is the atom of probability: **one single yes/no trial** that succeeds ($X = 1$) with probability $p$ and fails ($X = 0$) with probability $1 - p$. Think of shooting **1** basketball free throw with a 70% success rate ($p = 0.7$).
  - Mean: $\mathbb{E}[X] = p$.
  - Variance: $\operatorname{Var}(X) = p(1 - p)$. (Check: $X^2 = X$ for 0 and 1, so $\mathbb{E}[X^2] - (\mathbb{E}[X])^2 = p - p^2 = p(1 - p)$!)

- **Binomial($n, p$)** counts the **total number of successes** across **$n$ independent Bernoulli($p$) trials** — written in shorthand as $X \sim \text{Binomial}(n, p)$, where the squiggle $\sim$ means **"follows"** or **"is distributed as."** Think of shooting **5** independent free throws at $p = 0.7$. What is the chance you make *exactly* $k$ of them?
  - Each specific pattern with $k$ makes and $n - k$ misses (like `Make, Make, Make, Miss, Miss`) has probability $p^k (1-p)^{n-k}$.
  - From Chapter 1, there are $\binom{n}{k}$ different ways to choose *which* $k$ shots are the makes!
  - Multiply them together:
    $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \dots, n$$
  - Because $X$ is just the sum of $n$ independent Bernoulli($p$) variables, Linearity of Expectation and variance additivity immediately give:
    $$\mathbb{E}[X] = np, \qquad \operatorname{Var}(X) = np(1 - p)$$

**Worked Example (Free Throws):** Ryan makes 70% of his free throws ($p = 0.7$) and shoots $n = 5$ independent shots. What is the probability he makes **exactly 4**?
1. Choose which 4 of the 5 shots go in: $\binom{5}{4} = 5$.
2. Probability of 4 makes and 1 miss in one specific order: $(0.7)^4 (0.3)^1 = 0.2401 \times 0.3 = 0.07203$.
3. Multiply: $P(X = 4) = 5 \times 0.07203 = \mathbf{0.36015 \approx 36.0\%}$.
4. Expected makes: $\mathbb{E}[X] = 5 \times 0.7 = \mathbf{3.5}$ shots, with $\operatorname{Var}(X) = 5(0.7)(0.3) = \mathbf{1.05}$ ($\sigma_X = \sqrt{1.05} \approx 1.02$).

### 2.2 Geometric($p$) and Negative Binomial($r, p$): Waiting for Hits

**The Story:** Instead of fixing the number of tries $n$, fix the **goal** and count how many tries it takes!

- **Geometric($p$):** How many independent tries **until your very first success** (counting the winning try itself, so $X \in \{1, 2, 3, \dots\}$)?
  - To succeed for the first time on try $k$, you must fail $k - 1$ times in a row and then succeed on try $k$:
    $$P(X = k) = (1 - p)^{k - 1} p, \qquad k = 1, 2, 3, \dots$$
  - Mean: $\mathbb{E}[X] = \frac{1}{p}$ (super intuitive: if you win $25\% = \frac{1}{4}$ of the time, it takes $\frac{1}{0.25} = 4$ tries on average!).
  - Variance: $\operatorname{Var}(X) = \frac{1 - p}{p^2}$.
  - **Example:** Drawing cards from a shuffled deck *with replacement* until you pull a Heart ($p = 0.25$). The probability your first Heart arrives on draw 3 is $(0.75)^2(0.25) = 0.5625 \times 0.25 = \mathbf{0.140625 \approx 14.1\%}$. Expected draws $= \frac{1}{0.25} = \mathbf{4}$, $\operatorname{Var}(X) = \frac{0.75}{0.0625} = \mathbf{12}$.
  - **Memoryless quirk:** If you failed 10 times in a row already, the coin/deck doesn't remember — your remaining wait still starts fresh with average $\frac{1}{p}$!

- **Negative Binomial($r, p$):** Keep going until your **$r$-th success**! (It is literally the sum of $r$ independent Geometric($p$) waits!)
  - To hit your $r$-th success on try $k$ ($k \ge r$), the last try *must* be a success, and the previous $k - 1$ tries must contain the other $r - 1$ successes in any order:
    $$P(X = k) = \binom{k - 1}{r - 1} p^r (1 - p)^{k - r}, \qquad k = r, r+1, \dots$$
  - Mean: $\mathbb{E}[X] = \frac{r}{p}$, Variance: $\operatorname{Var}(X) = \frac{r(1 - p)}{p^2}$.
  - **Example:** Flip a fair coin ($p = 0.5$) until you collect **$r = 3$ Heads**. Probability it takes *exactly* $k = 5$ flips:
    $$P(X = 5) = \binom{5-1}{3-1}(0.5)^3(0.5)^{2} = \binom{4}{2}(0.5)^5 = 6 \times \frac{1}{32} = \frac{6}{32} = \mathbf{0.1875 = 18.75\%}$$
    Expected flips: $\frac{3}{0.5} = \mathbf{6}$.

> **Level-Up Math (Optional Deep Dive):**
> Watch out when reading different textbooks or Python libraries (`scipy.stats`): some authors define Geometric and Negative Binomial as the number of **failures before** the 1st (or $r$-th) success, starting at $0$ instead of $1$ (so $\mathbb{E}[Y] = \frac{1-p}{p}$ and $\frac{r(1-p)}{p}$, shifting the mean down by $1$ or $r$ while keeping the exact same variance!). Always check whether a source starts counting at $0$ or at $1$.

### 2.3 Hypergeometric($N, K, n$): Drawing Without Replacement

**The Story:** What if you draw from a finite jar **without putting items back**? Now each draw changes the odds for the next draw, so trials are *not* independent — Binomial doesn't apply!

Suppose a jar has $N$ marbles total, $K$ of them are red (and $N - K$ are blue), and you grab a handful of $n$ marbles all at once. Let $X$ = number of red marbles in your hand. Count favorable hands over total hands using Chapter 1 combinations:

$$
P(X = k) = \frac{\binom{K}{k}\binom{N - K}{n - k}}{\binom{N}{n}}
$$

**Worked Example (Marble Jar):** A jar holds $N = 10$ marbles: $K = 4$ red and $6$ blue. You draw $n = 3$ without replacement. What is the probability of getting **exactly $k = 2$ red** marbles?
1. Ways to choose 2 of the 4 red marbles: $\binom{4}{2} = 6$.
2. Ways to choose 1 of the 6 blue marbles: $\binom{6}{1} = 6$.
3. Total ways to choose any 3 of the 10 marbles: $\binom{10}{3} = \frac{10 \times 9 \times 8}{3 \times 2 \times 1} = 120$.
4. Divide: $P(X = 2) = \frac{6 \times 6}{120} = \frac{36}{120} = \mathbf{0.30 = 30\%}$.

Notice the mean is still $\mathbb{E}[X] = n\frac{K}{N} = 3 \times \frac{4}{10} = \mathbf{1.2}$ (by Linearity of Expectation on indicator switches!), while the variance shrinks slightly compared to Binomial because the finite jar keeps extreme streaks in check:
$$
\operatorname{Var}(X) = n\frac{K}{N}\left(1 - \frac{K}{N}\right)\frac{N - n}{N - 1} = 3(0.4)(0.6)\frac{7}{9} = 0.72 \times \frac{7}{9} = \mathbf{0.56}
$$

### 2.4 Poisson($\lambda$): Counting Random Arrivals in a Window

**The Story:** How many text messages ping your phone between 4:00 and 5:00 PM? How many goals are scored in a 90-minute soccer match? How many chocolate chips land in one cookie?

There is no fixed number of "trials $n$" — instead, independent events pop up randomly at a steady average rate of **$\lambda$** (Greek letter "lambda") events per window. Think of slicing an hour into $n = 3{,}600$ one-second slivers, each with a tiny probability $p = \lambda / 3{,}600$ of a text arriving. As $n \to \infty$ and $p \to 0$ with $np = \lambda$ held fixed, the Binomial($n, p$) formula morphs smoothly into the **Poisson($\lambda$)** distribution:

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots
$$

(Here $e \approx 2.71828$ is Euler's famous constant.) Remarkably, for Poisson, the **mean and variance are identical**:

$$
\mathbb{E}[X] = \lambda, \qquad \operatorname{Var}(X) = \lambda
$$

**Worked Example (Text Messages):** You receive an average of $\lambda = 3$ texts per hour (independently and randomly). Using $e^{-3} \approx 0.04979$:
- Probability of **0 texts** in the next hour:
  $$P(X = 0) = \frac{3^0 e^{-3}}{0!} = \frac{1 \times 0.04979}{1} \approx \mathbf{0.0498 \text{ (about 5.0\%)}}$$
- Probability of **at least 1 text**: by the Complement Rule, $1 - 0.0498 = \mathbf{0.9502 \text{ (95.0\%)}}$.
- Probability of **exactly 2 texts**:
  $$P(X = 2) = \frac{3^2 e^{-3}}{2!} = \frac{9 \times 0.04979}{2} \approx \mathbf{0.2240 \text{ (22.4\%)}}$$

### 2.5 Discrete Uniform($a, b$): Pure Fairness

Every integer from $a$ to $b$ (there are $m = b - a + 1$ of them) has the exact same probability $\frac{1}{m}$. A fair 6-sided die is Discrete Uniform($1, 6$), with $\mathbb{E}[X] = \frac{a + b}{2} = 3.5$ and $\operatorname{Var}(X) = \frac{m^2 - 1}{12} = \frac{35}{12} \approx 2.92$.

> **Pause & Predict #1**
> Match each real-world scenario to the right discrete distribution (**Binomial**, **Geometric**, **Hypergeometric**, or **Poisson**):
> 1. You deal 5 cards from a 52-card deck (without putting them back) and count how many Aces you got.
> 2. You count how many shooting stars flash across the sky in 1 hour on a clear night.
> 3. You roll a fair 6-sided die repeatedly until your very first `6` appears.
> 4. You guess randomly on 10 true-or-false quiz questions and count how many you get right.
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Hypergeometric** — drawing 5 cards *without replacement* from a finite deck of 52 (4 Aces, 48 non-Aces).
> 2. **Poisson** — counting random, independent events arriving at a steady average rate in a fixed 1-hour window.
> 3. **Geometric** — counting independent trials until the *first* success ($p = 1/6$).
> 4. **Binomial** — fixed number of $n = 10$ independent yes/no trials with constant $p = 0.5$.
>
> </details>

---

## 3. The Continuous Distributions (Measuring Things)

Now we step from counting whole items to measuring smooth quantities — time, height, scores, and even *unknown probabilities*!

### 3.1 Continuous Uniform($a, b$): The Flat Rectangle

**The Story:** Suppose a city bus runs strictly every **12 minutes**, and you walk up to the stop at a completely random moment without checking the schedule. Your wait time $X$ is equally likely to be *any* number between $a = 0$ and $b = 12$ minutes.

Because the total area under the flat rectangle from $0$ to $12$ must equal $1$, its PDF height is:
$$
f_X(x) = \frac{1}{b - a} = \frac{1}{12} \quad \text{for } 0 \le x \le 12 \quad (\text{and } 0 \text{ outside})
$$

- Probability you wait **3 minutes or less**: area of rectangle from $0$ to $3$ $= 3 \times \frac{1}{12} = \frac{3}{12} = \mathbf{25\%}$.
- Probability you wait **between 4 and 9 minutes**: width $9 - 4 = 5$, so area $= 5 \times \frac{1}{12} = \frac{5}{12} \approx \mathbf{41.7\%}$.
- Mean: midpoint $\mathbb{E}[X] = \frac{a + b}{2} = \mathbf{6}$ minutes.
- Variance: $\operatorname{Var}(X) = \frac{(b - a)^2}{12} = \frac{12^2}{12} = \mathbf{12}$ ($\sigma_X = \sqrt{12} \approx 3.46$ min).

### 3.2 Normal / Gaussian($\mu, \sigma^2$): The Famous Bell Curve

**The Story:** Look at the heights of 10,000 eighth-graders, measurement errors on a lab scale, or the sum of 50 coin flips. Whenever an outcome is the result of **adding up lots of small, independent nudges** (some slightly positive, some slightly negative), it molds into the smooth symmetric bell curve called the **Normal** (or **Gaussian**) distribution, written $\mathcal{N}(\mu, \sigma^2)$.

Two numbers completely specify any Normal curve:
- **$\mu$ (mean):** where the peak sits (its center).
- **$\sigma$ (standard deviation):** how wide or skinny the bell spreads.

```text
                       ___
                    .-'   '-.
                  .'    |    '.
                .'      |      '.
              .'    34% | 34%    '.
           .-'   13.5%  |  13.5%   '-.
      __.-' 2.35% |     |     | 2.35% '-.__
  ----+-----+-----+-----+-----+-----+-----+----
    mu-3s mu-2s mu-1s  mu   mu+1s mu+2s mu+3s
            |<------ 68% ------>|
      |<----------- 95% ----------->|
  |<-------------- 99.7% -------------->|
```

Memorize the **68–95–99.7 Rule** (also called the Empirical Rule) — it lets you eyeball Normal probabilities in seconds:
- About **68%** of values lie within $\mathbf{1\sigma}$ of the mean ($\mu - \sigma$ to $\mu + \sigma$).
- About **95%** of values lie within $\mathbf{2\sigma}$ of the mean ($\mu - 2\sigma$ to $\mu + 2\sigma$).
- About **99.7%** of values lie within $\mathbf{3\sigma}$ of the mean ($\mu - 3\sigma$ to $\mu + 3\sigma$).

For example, if 8th-grade heights follow $\mathcal{N}(160\text{ cm}, 8^2)$, then ~68% of students are between $152$ and $168\text{ cm}$, ~95% are between $144$ and $176\text{ cm}$, and ~99.7% are between $136$ and $184\text{ cm}$!

#### Comparing Apples and Oranges: z-Scores

How do you compare a score on two completely different tests? You convert each score into a **z-score**, which measures **how many standard deviations above or below the mean** a value sits:

$$
z = \frac{x - \mu}{\sigma}
$$

**Worked Example:** Ryan scores **90** on his Math test (class $\mu = 75, \sigma = 10$) and **90** on his Science test (class $\mu = 80, \sigma = 5$). On which test did he stand out *more* relative to his classmates?
- Math: $z_{\text{math}} = \frac{90 - 75}{10} = \frac{15}{10} = \mathbf{+1.5}$ standard deviations above the mean.
- Science: $z_{\text{sci}} = \frac{90 - 80}{5} = \frac{10}{5} = \mathbf{+2.0}$ standard deviations above the mean!

Even though both raw scores were 90, his Science score was **+2.0 standard deviations** above average (roughly top 2.5%, since 95% lie within $\pm 2\sigma$, leaving 2.5% in each tail!), making it a more standout performance than Math!

> **Level-Up Math (Optional Deep Dive):**
> The exact Normal PDF is:
> $$f_X(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left(-\frac{(x - \mu)^2}{2\sigma^2}\right).$$
> Subtracting $\mu$ and dividing by $\sigma$ transforms *any* Normal $X \sim \mathcal{N}(\mu, \sigma^2)$ into the **Standard Normal** $Z \sim \mathcal{N}(0, 1)$, whose CDF is written $\Phi(z)$. Because $e^{-z^2/2}$ has no elementary antiderivative, we evaluate $\Phi(z)$ numerically (with tables, calculators, or code).

### 3.3 Exponential($\lambda$): The Memoryless Wait

**The Story:** Meet the **continuous cousin of the Geometric distribution**! If text messages arrive as a Poisson process at an average rate of $\lambda$ per minute, how long $T$ do you wait until the *very next* message pings?

That waiting time follows the **Exponential($\lambda$)** distribution:
- **PDF:** $f_T(t) = \lambda e^{-\lambda t}$ for $t \ge 0$ (steepest right at $t = 0$, sloping down smoothly to the right).
- **CDF:** $F_T(t) = P(T \le t) = 1 - e^{-\lambda t}$, so the **survival probability** (waiting *longer* than $t$) is super clean:
  $$P(T > t) = e^{-\lambda t}$$
- **Mean:** $\mathbb{E}[T] = \frac{1}{\lambda}$, **Variance:** $\operatorname{Var}(T) = \frac{1}{\lambda^2}$.

**Worked Example & The Memorylessness Property:** Suppose random customer support chats arrive at a rate of $\lambda = 0.1$ per minute (an average wait of $\frac{1}{0.1} = 10$ minutes).
- Probability you wait more than 10 minutes: $P(T > 10) = e^{-(0.1)(10)} = e^{-1} \approx \mathbf{0.3679 \text{ (36.8\%)}}$.
- Now suppose you have **already waited 5 quiet minutes** ($T > 5$). What is the probability you have to wait *another* 10 minutes (total $T > 15$)? Apply Chapter 2's conditional probability definition!
  $$P(T > 15 \mid T > 5) = \frac{P(T > 15 \cap T > 5)}{P(T > 5)} = \frac{P(T > 15)}{P(T > 5)} = \frac{e^{-0.1(15)}}{e^{-0.1(5)}} = \frac{e^{-1.5}}{e^{-0.5}} = e^{-1.0} = P(T > 10)!$$

Wait — having already waited 5 minutes did **not** make the next message any "more due"! In general, $P(T > s + t \mid T > s) = P(T > t)$. That eerie property is called **memorylessness** — Exponential is the *only* continuous distribution that forgets how long you've already waited!

### 3.4 Beta($\alpha, \beta$): A Distribution Over Probabilities!

**The Story:** Every distribution above modeled a *random outcome* when we already knew the probability $p$. Now flip the camera around! Suppose someone hands you a weird bent coin, and **you don't know its Heads probability $p$**. All you know is $p$ lives somewhere between $0$ and $1$.

How do you draw a curve describing your *uncertainty* about an unknown probability $p$? Use the **Beta($\alpha, \beta$)** distribution! It lives strictly on $[0, 1]$ and is controlled by two positive shape numbers, $\alpha$ ("alpha") and $\beta$ ("beta"):

- **Intuition:** Think of $\alpha - 1$ as your starting count of "virtual Heads" and $\beta - 1$ as your starting count of "virtual Tails" (so $\alpha = 1, \beta = 1$ means zero virtual flips seen so far, and every virtual Head or Tail adds $1$ to $\alpha$ or $\beta$!).
- **Mean:** $\mathbb{E}[X] = \frac{\alpha}{\alpha + \beta}$.
- **Shape behavior:**
  - **$\text{Beta}(1, 1)$:** Completely flat on $[0, 1]$ — identical to Continuous Uniform($0, 1$)! ("I have zero clue what $p$ is; every value from $0$ to $1$ is equally plausible.") Mean $= 0.50$, $\sigma \approx 0.289$.
  - **$\text{Beta}(2, 2)$:** A gentle dome centered at $0.50$ ($\sigma \approx 0.224$): "I suspect the coin is probably somewhat near fair, not crazy extreme."
  - **$\text{Beta}(8, 2)$:** Tilted strongly toward $0.80$ ($\sigma \approx 0.121$): "Looks like an ~80% Heads coin, though there's still wiggle room."
  - **$\text{Beta}(16, 4)$:** Still centered at $\frac{16}{20} = 0.80$, but much taller and skinnier ($\sigma \approx 0.087$) — more evidence shrinks your uncertainty!

Hold onto $\text{Beta}(\alpha, \beta)$ tightly — in Chapter 5, it becomes the superstar engine of **Bayesian learning from data**!

### 3.5 Brief Cameos: Gamma and Chi-Square

Two more members of our family tree pop up constantly in statistics and science, and both are super easy to picture once you know Exponential and Normal:

- **Gamma($r, \lambda$):** Just as Negative Binomial waits for the $r$-th discrete success, **Gamma** models the continuous wait time until the **$r$-th Poisson event** (the sum of $r$ independent Exponential($\lambda$) waits!). Its mean is $\frac{r}{\lambda}$ and its variance is $\frac{r}{\lambda^2}$.
- **Chi-Square ($\chi^2_k$):** Take $k$ independent Standard Normal variables $Z_1, Z_2, \dots, Z_k$, square each one, and add them up:
  $$Q = Z_1^2 + Z_2^2 + \dots + Z_k^2 \sim \chi^2_k$$
  Because squares are never negative, $\chi^2_k$ lives on $[0, \infty)$ with mean $k$ and variance $2k$. Scientists use it as a "weirdness meter" to test whether observed data strays too far from a theoretical model (for instance, checking if a 6-sided die is loaded!). Bonus family secret: $\chi^2_k$ is actually a special case of Gamma!

> **Level-Up Math (Optional Deep Dive):**
> - The Beta PDF is $f(x) = \frac{1}{B(\alpha, \beta)} x^{\alpha - 1}(1 - x)^{\beta - 1}$ for $x \in [0, 1]$, with variance $\operatorname{Var}(X) = \frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$.
> - The Gamma PDF (rate parameterization) is $f(x) = \frac{\lambda^r}{\Gamma(r)} x^{r-1} e^{-\lambda x}$ for $x > 0$, where $\Gamma(r) = (r-1)!$ for positive integers $r$. Setting $r = k/2$ and $\lambda = 1/2$ yields the exact $\chi^2_k$ distribution!

---

## 4. Two Variables Together: Joint, Marginal, and Conditional Distributions

In the real world, random variables rarely travel solo. What if we watch **two** random variables on the same morning:
- $X$ = Morning Weather (`Dry` or `Rainy`), and
- $Y$ = School Bus Delay in minutes (`0`, `10`, or `20`).

A **Joint Distribution** puts every combination $(x, y)$ into a single 2D grid showing $p_{X,Y}(x, y) = P(X = x \text{ and } Y = y)$. Every cell inside the grid must be $\ge 0$, and **all 6 inner cells must sum to $1.00$**.

| Weather ($X$) $\setminus$ Delay ($Y$) | 0 min | 10 min | 20 min | **Row Total: $p_X(x)$ (Marginal)** |
| :--- | :---: | :---: | :---: | :---: |
| **Dry** | $0.49$ | $0.14$ | $0.07$ | **$0.70$** |
| **Rainy** | $0.06$ | $0.12$ | $0.12$ | **$0.30$** |
| **Column Total: $p_Y(y)$ (Marginal)** | **$0.55$** | **$0.26$** | **$0.19$** | **$1.00$** |

Look how cleanly **three** core ideas jump straight off this single table:

1. **Joint Probability $p_{X,Y}(x, y)$:** Read one inner cell. For example, the chance of a *Rainy morning AND a 20-minute delay* is $p_{X,Y}(\text{Rainy}, 20) = \mathbf{0.12}$ (12%).
2. **Marginal Distributions $p_X(x)$ and $p_Y(y)$:** Want to ignore one variable and look only at the other? Simply sum across the rows or down the columns — and write the totals in the **margins** of the table! (That is literally why they are called *marginal* distributions!)
   - Overall chance of Rain: $p_X(\text{Rainy}) = 0.06 + 0.12 + 0.12 = \mathbf{0.30}$.
   - Overall chance of a 0-minute delay: $p_Y(0) = 0.49 + 0.06 = \mathbf{0.55}$.
3. **Conditional Distribution $p_{Y \mid X}(y \mid x)$:** Suppose you look outside and see it is **Rainy**! Just like Chapter 2, shrink the universe to ONLY the `Rainy` row (`0.06`, `0.12`, `0.12`, total `0.30`), and divide each cell by the row total `0.30` so the row adds back up to $1.00$:
   $$p_{Y \mid X}(0 \mid \text{Rainy}) = \frac{0.06}{0.30} = \mathbf{0.20}, \qquad p_{Y \mid X}(10 \mid \text{Rainy}) = \frac{0.12}{0.30} = \mathbf{0.40}, \qquad p_{Y \mid X}(20 \mid \text{Rainy}) = \frac{0.12}{0.30} = \mathbf{0.40}$$
   Check: $0.20 + 0.40 + 0.40 = 1.00$! On a rainy morning, there is a 40% chance of a 20-minute delay (compared to only $\frac{0.07}{0.70} = 10\%$ on a dry morning!).

4. **Testing Independence on a Joint Table:** Two random variables $X$ and $Y$ are **independent** if and only if *every single inner cell* equals the product of its row marginal and column marginal: $p_{X,Y}(x, y) = p_X(x)\,p_Y(y)$.
   - Test cell `(Dry, 0)`: $p_X(\text{Dry}) \times p_Y(0) = 0.70 \times 0.55 = \mathbf{0.385}$, which does **not** equal the actual cell value **$0.49$**!
   - So Weather and Bus Delay are **dependent** — exactly as common sense predicts!

> **Level-Up Math (Optional Deep Dive):**
> For two **continuous** random variables $(X, Y)$, picture the joint PDF $f_{X,Y}(x, y)$ as a 3D mountain range hovering over the $xy$-plane, where **volume** under the surface equals probability (total volume $= 1$). Marginalizing replaces summing across a row with integrating out the other variable:
> $$f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy, \qquad f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)},$$
> and $X, Y$ are independent if and only if $f_{X,Y}(x, y) = f_X(x)\,f_Y(y)$ everywhere.

> **Pause & Predict #2**
> Look at the Weather & Bus Delay joint table above. Suppose you don't look outside yet, and the bus arrives **20 minutes late** ($Y = 20$). Using the `20 min` column, what is the conditional probability that it is **Rainy** ($p_{X \mid Y}(\text{Rainy} \mid 20)$)?
>
> <details>
> <summary>Check your thinking</summary>
>
> Shrink the universe to the `20 min` column! Its cells are `0.07` (Dry) and `0.12` (Rainy), with column total $p_Y(20) = 0.19$.
> Divide the Rainy cell by the column total:
> $$p_{X \mid Y}(\text{Rainy} \mid 20) = \frac{0.12}{0.19} \approx \mathbf{0.6316 \text{ (63.2\%)}}$$
> (Notice that slicing a joint table by a column is literally Bayes' Theorem in visual form!)
>
> </details>

---

## 5. Quick-Reference Cheat Sheet

| Distribution | Type | Story | Mean $\mathbb{E}[X]$ | Variance $\operatorname{Var}(X)$ |
| :--- | :--- | :--- | :---: | :---: |
| **Bernoulli($p$)** | Discrete | 1 yes/no trial | $p$ | $p(1-p)$ |
| **Binomial($n, p$)** | Discrete | Successes in $n$ independent trials | $np$ | $np(1-p)$ |
| **Geometric($p$)** | Discrete | Trials until 1st success (starts at 1) | $1/p$ | $(1-p)/p^2$ |
| **Neg. Binomial($r, p$)** | Discrete | Trials until $r$-th success (starts at $r$) | $r/p$ | $r(1-p)/p^2$ |
| **Hypergeometric($N,K,n$)** | Discrete | Draws *without* replacement | $n\frac{K}{N}$ | $n\frac{K}{N}(1-\frac{K}{N})\frac{N-n}{N-1}$ |
| **Poisson($\lambda$)** | Discrete | Independent events in a fixed window | $\lambda$ | $\lambda$ |
| **Cont. Uniform($a, b$)** | Continuous | Equally likely anywhere in $[a, b]$ | $(a+b)/2$ | $(b-a)^2/12$ |
| **Normal($\mu, \sigma^2$)** | Continuous | Bell curve from adding many small effects | $\mu$ | $\sigma^2$ |
| **Exponential($\lambda$)** | Continuous | Memoryless wait until next Poisson event | $1/\lambda$ | $1/\lambda^2$ |
| **Beta($\alpha, \beta$)** | Continuous | Belief distribution over a probability $p \in [0,1]$ | $\frac{\alpha}{\alpha+\beta}$ | $\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ |
| **Gamma($r, \lambda$)** | Continuous | Wait time until $r$-th Poisson event | $r/\lambda$ | $r/\lambda^2$ |
| **Chi-Square($\chi^2_k$)** | Continuous | Sum of $k$ squared Standard Normals | $k$ | $2k$ |

> **Pause & Predict #3**
> Suppose a lightbulb's lifetime follows an Exponential distribution with an average life of 1,000 hours ($\lambda = \frac{1}{1000}$ per hour). After it has already burned faithfully for 900 hours, how many *additional* hours do you expect it to last — 100 hours, or 1,000 hours?
>
> <details>
> <summary>Check your thinking</summary>
>
> Under an Exponential model, **1,000 more hours**! Because Exponential is **memoryless**, surviving 900 hours does not wear the bulb out at all. (And that's also a great real-world sanity check: real mechanical parts *do* wear out with age, so engineers use Exponential for random sudden shocks — like lightning strikes or radioactive atoms — and switch to wear-out distributions like Gamma or Weibull for aging parts!)
>
> </details>

---

## 6. Watch Out! Common Traps

1. **Using Binomial when drawing without replacement from a small group.** If you pull 5 cards from a 52-card deck, use **Hypergeometric** (Binomial is only a safe shortcut when the population $N$ is huge compared to your sample $n$, like surveying 100 people out of 10 million!).
2. **Assuming everything in nature is Normal.** Many real-world quantities — like household income, viral video views, or earthquake magnitudes — are wildly **skewed** with long tails, NOT symmetric bell curves. Always check the story before reaching for 68–95–99.7!
3. **Mixing up rate $\lambda$ and average wait time $1/\lambda$ in Exponential.** If buses arrive at rate $\lambda = 0.2$ buses per minute, the average wait is $\frac{1}{0.2} = 5$ minutes — *not* $0.2$ minutes! Always check units (`events per minute` vs. `minutes per event`).
4. **Forgetting to re-normalize when slicing a joint table.** A conditional distribution $p_{Y \mid X}(y \mid x)$ must sum to **$1$** across $y$ — don't just read the raw joint cells without dividing by the row (or column) marginal!

---

## 7. Chapter Takeaways

- Every major distribution captures a **reusable real-world story**: Binomial counts fixed-trial successes, Geometric/Negative Binomial count trials until hits, Hypergeometric draws without replacement, and Poisson counts random arrivals per window.
- Continuous distributions model smooth intervals via area: **Uniform** is flat, **Normal** is the bell curve summarized by 68–95–99.7 and **z-scores**, **Exponential** is the memoryless wait between Poisson arrivals, **Beta** encodes beliefs over probabilities in $[0, 1]$, and **Gamma / $\chi^2$** generalize waiting times and squared deviations.
- **Joint tables** capture two variables at once: sum into the edges to get **marginals**, slice and re-normalize to get **conditionals**, and check if every cell equals `row marginal × column marginal` to test **independence**.

**Where we go next:** We claimed earlier that adding up lots of independent random variables magically creates the Normal bell curve — *why* does that happen, and what else happens when randomness repeats hundreds or thousands of times? In **Chapter 5**, we explore the deep laws of large numbers, Markov chains, information entropy, and how statisticians actually learn from data.
