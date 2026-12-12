# Chapter 07: Grammars, Pushdown Automata & The Chomsky Hierarchy

> **Big Idea in One Sentence:** Giving a finite automaton a single stack of memory unlocks Context-Free Grammars—the nested blueprint behind math formulas, HTML, and programming languages—and reveals a four-level hierarchy of computational power.

> **Reading Time:** ~15 min | **Prerequisites:** Chapter 06 (DFAs, NFAs, and the Pumping Lemma) | **Interactive Lab:** None (revisit Chapter 06's DFA Lab or preview Chapter 08's Turing Machine Lab!)

## The Everyday Hook

Open any webpage and peek at its HTML source code, or look closely at a math expression from algebra class:

- Math: `((2 + 3) * (4 + (5 - 1)))`
- HTML: `<div><section><p><b>Hello, Ryan!</b></p></section></div>`
- Code: `if (score > 10) { if (lives > 0) { levelUp(); } }`

Notice what all three share: **Russian nesting dolls!** Every opening `(` needs a matching closing `)`. Every `<div>` opened on the outside must be closed by `</div>` *after* every inner `<p>` and `<b>` finishes closing.

In Chapter 06, we proved using the Pigeonhole Principle that **no Finite Automaton can handle unlimited nesting**. A DFA only has a fixed number of rooms—it runs out of fingers to count how many `(` brackets are currently open!

So how on earth does your web browser check nested HTML tags, or your calculator evaluate deeply nested parentheses, or Python parse nested `if` statements?

They climb to **Step 2** of the computation staircase! We are going to look at this new level from two opposite angles that turn out to be identical twins:
1. A **recipe for generating** nested strings: **Context-Free Grammars (CFGs)**.
2. A **machine for recognizing** nested strings: **Pushdown Automata (PDAs)**.

---

## 1. Context-Free Grammars (CFGs): Growing Sentences Like Trees

Instead of reading a string left-to-right like a DFA, a **Context-Free Grammar** *grows* a string from the top down using substitution rules—just like expanding an outline into a full essay!

A CFG has four ingredients:
1. **Nonterminals (Variables):** Capital-letter placeholders like `S`, `E`, `T` that are NOT finished yet and must be expanded.
2. **Terminals:** The final, real characters of the alphabet (like `0`, `1`, `+`, `*`, `(`, `)`) that stay in the finished string.
3. **Production Rules:** Rewrite instructions of the form `Variable -> replacement` (read `|` as "or").
4. **Start Variable:** The single variable (usually `S`) where every derivation begins.

Why is it called **"context-free"**? Because a rule like $S \to 0S1$ applies to $S$ **no matter what symbols sit to the left or right of $S$**—the replacement ignores its surrounding context!

### Worked Example 1: Cracking $0^n 1^n$ in One Line!

Remember $L = \{0^n 1^n : n \ge 0\}$, the nemesis that broke every DFA in Chapter 06? Watch how effortlessly a CFG generates it with just **one** rule:

$$S \to 0S1 \text{ } | \text{ } \varepsilon$$

In plain English: *"To build a valid string, either wrap a smaller valid string inside a matching `0` on the left and `1` on the right, OR stop and write the empty string $\varepsilon$!"*

Let's **derive** `000111` (the `=>` arrow means "apply one rewrite rule"):

$$S \Rightarrow 0S1 \Rightarrow 00S11 \Rightarrow 000S111 \Rightarrow 000\varepsilon 111 = 000111$$

Every time you add a `0` on the left, the rule **automatically** glues its twin `1` on the right! You can nest this 3 times or 3 million times—the counts stay locked together forever!

### Worked Example 2: Parse Trees & The Danger of Ambiguity

When we draw a derivation as a branching family tree, we get a **parse tree**—the exact structure a compiler builds to understand what your code *means*!

Suppose we write a quick grammar for arithmetic with `+`, `*`, and numbers (`num`):

$$E \to E + E \text{ } | \text{ } E * E \text{ } | \text{ } (E) \text{ } | \text{ } \text{num}$$

Try building a parse tree for `2 + 3 * 4`. Uh-oh! There are **TWO DIFFERENT parse trees** for the exact same string!

```text
      Tree A: (2 + 3) * 4 = 20               Tree B: 2 + (3 * 4) = 14

               E                                      E
             / | \                                  / | \
            E  *  E                                E  +  E
          / | \    \                              /    / | \
         E  +  E    4                            2    E  *  E
        /       \                                    /       \
       2         3                                  3         4
```

**Disaster!** Tree A evaluates to **20**, while Tree B evaluates to **14**! When a grammar allows more than one parse tree (equivalently, more than one leftmost derivation) for the same string, we call the grammar **ambiguous**.

Another famous programming bug caused by ambiguity is the **"dangling `else`"** problem:

```text
if (raining) if (haveUmbrella) walk(); else stayHome();
```

Does `else stayHome()` belong to the *inner* `if (haveUmbrella)` or the *outer* `if (raining)`? An ambiguous grammar permits BOTH trees!

**How do compiler engineers fix ambiguity?** For math expressions, we split `E` into **precedence layers**—Expressions (`E` for addition), Terms (`T` for multiplication), and Factors (`F` for parentheses and numbers):

$$E \to E + T \text{ } | \text{ } T$$
$$T \to T * F \text{ } | \text{ } F$$
$$F \to (E) \text{ } | \text{ } \text{num}$$

Now `2 + 3 * 4` has ONLY ONE valid parse tree—Tree B (`2 + (3 * 4) = 14`), because multiplication sits lower in the tree (tighter binding!) than addition!

<details><summary>Go Deeper: The Real Math Behind It</summary>

Formally, a **Context-Free Grammar** is a 4-tuple $G = (V, \Sigma, R, S)$, where:

- $V$ is a finite set of **variables (nonterminals)**.
- $\Sigma$ is a finite set of **terminals** disjoint from $V$ ($V \cap \Sigma = \emptyset$).
- $R$ is a finite set of **production rules**, each of the form $A \to \alpha$, where $A \in V$ and $\alpha \in (V \cup \Sigma)^*$.
- $S \in V$ is the **start variable**.

If $u A v$ is a string of variables and terminals and $A \to \alpha$ is a rule in $R$, we write $u A v \Rightarrow u \alpha v$ (a single derivation step). Writing $S \Rightarrow^* w$ means $w$ can be reached from $S$ in zero or more steps. The **language generated by $G$** is:

$$L(G) = \{ w \in \Sigma^* : S \Rightarrow^* w \}$$

A language $L$ is called a **Context-Free Language (CFL)** if there exists a CFG $G$ such that $L = L(G)$. (Fun fact: there even exist *inherently ambiguous* CFLs where EVERY grammar for the language is ambiguous—such as $\{a^i b^j c^k : i = j \text{ or } j = k\}$!)

</details>

---

## 2. Pushdown Automata (PDAs): A DFA with a Stack of Cafeteria Trays

Now let's ask the machine question: what hardware upgrade turns a DFA into a recognizer for Context-Free Languages?

**Give it a STACK!**

Picture a spring-loaded stack of cafeteria trays. You can ONLY interact with the **very top** tray:
- **Push:** Put a new symbol on top of the stack (pushing the older ones down).
- **Pop:** Lift off and read the top symbol (exposing the one underneath).
- **Rule:** You can NEVER peek at the middle or bottom of the stack without popping everything above it first! (Computer scientists call this **LIFO**: *Last In, First Out*.)

A **Pushdown Automaton (PDA)** is simply an NFA equipped with one unbounded stack! At every step, it looks at three things:
1. Its current state,
2. The next input symbol (or $\varepsilon$ for a free move), and
3. The symbol currently sitting on **top of the stack**.

Then it switches to a new state and replaces that top stack symbol (either popping it, keeping it, or pushing a new symbol on top).

```text
          Input tape:   0   0   0   1   1   1
                            ^
                       [ Finite Control ]
                       [  (like an NFA) ]
                            |  push / pop
                            v
                         |  X  |  <-- Top of Stack (LIFO!)
                         |  X  |
                         |  Z  |  <-- Bottom Marker
                         +-----+
```

### Worked Trace 1: Recognizing $0^n 1^n$

Let's trace how a PDA recognizes `000111` using a bottom-of-stack marker `Z` so it knows when the stack is empty:
- **Phase 1 (`q_push`):** Push `Z` onto the stack at the start. For every `0` read, push an `X` onto the stack!
- **Phase 2 (`q_pop`):** As soon as a `1` arrives, switch to `q_pop` and pop one `X` for every `1` read! (If you ever see another `0` in `q_pop`, crash/reject!)
- **Finish (`((q_accept))`):** When input ends and the top of the stack is `Z` (meaning all `X`s got matched 1-to-1!), pop `Z` and jump to `((q_accept))`!

| Step | Unread Input | Current State | Action | Stack (Top on Left) |
| :--- | :---: | :---: | :--- | :--- |
| 0 | `000111` | `q_start` | Push bottom marker `Z` | `Z` |
| 1 | `00111` | `q_push` | Read `0`, push `X` | `X Z` |
| 2 | `0111` | `q_push` | Read `0`, push `X` | `X X Z` |
| 3 | `111` | `q_push` | Read `0`, push `X` | `X X X Z` |
| 4 | `11` | `q_pop` | Read `1`, pop `X` | `X X Z` |
| 5 | `1` | `q_pop` | Read `1`, pop `X` | `X Z` |
| 6 | $\varepsilon$ | `q_pop` | Read `1`, pop `X` | `Z` |
| 7 | $\varepsilon$ | `((q_accept))` | See `Z` at end of input, pop `Z` | *(empty)* $\rightarrow$ **ACCEPT!** |

Notice what happens on `00111`: Steps 1–2 push two `X`s and Steps 3–4 pop them, so at Step 5 the stack only has `Z` left when the third `1` arrives—there is no `X` to pop, so it **REJECTS**! On `00011`, input runs out while an extra `X` is still sitting on top of `Z`, so it never reaches `((q_accept))`—**REJECTS**!

### Worked Trace 2: Recognizing Even-Length Palindromes ($w w^R$)

A **palindrome** reads the exact same forward and backward, like `0110` or `1001` or `010010`. (Here $w^R$ means the string $w$ written in reverse!)

Because a stack reverses the order of everything you push onto it (*Last In, First Out!*), a PDA is a natural palindrome detector! Watch what happens on `0110`:
1. Push symbols onto the stack as you read: push `0`, then push `1` $\rightarrow$ stack holds `1 0 Z` (top on left!).
2. **At the exact midpoint**, take a free $\varepsilon$-jump into `q_match`!
3. Now read the second half and pop-and-compare:
   - Read `1`, top of stack is `1` $\rightarrow$ MATCH! Pop `1` (stack: `0 Z`).
   - Read `0`, top of stack is `0` $\rightarrow$ MATCH! Pop `0` (stack: `Z`).
4. End of input with `Z` on top $\rightarrow$ **ACCEPT!**

WAIT A SECOND! Stop and ask a killer question about Step 2: **How did the PDA know that the midpoint of `0110` was right after `01`?!**

---

## 3. Huge Twist: Nondeterministic PDAs Beat Deterministic PDAs!

Remember Chapter 06, where NFAs and DFAs had the **exact same power**?

Hold onto your hat: **for Pushdown Automata, that equivalence BREAKS!**

$$\text{Deterministic PDAs (DPDAs)} \subset \text{Nondeterministic PDAs (NPDAs)}$$

Nondeterministic PDAs are **STRICTLY MORE POWERFUL** than Deterministic PDAs!

Our palindrome puzzle just showed you *why*! Compare two languages:
- **Marked Palindromes:** $L_{\text{mid}} = \{ w \text{#} w^R : w \in \{0, 1\}^* \}$ (like `01#10`).
  - A **Deterministic PDA** handles this easily! Push everything until you see the middle signpost `#`, then switch to popping and matching. Zero guesswork!
- **Unmarked Even Palindromes:** $L_{\text{pal}} = \{ w w^R : w \in \{0, 1\}^* \}$ (like `0110` or `01100110`).
  - Suppose you are reading `0110...` from left to right with NO `#` signpost. When the second `1` arrives, is that the midpoint of `0110`, OR are you only halfway through `01100110`?
  - A **Deterministic PDA** has to commit! If it starts popping its stack to check `0110`, it **destroys** the saved `1` and `0`—so if four more symbols `0110` follow right after, its memory is already gone!
  - A **Nondeterministic PDA**, however, simply **clones itself at every single step** via an $\varepsilon$-jump! One clone says *"I bet the midpoint is RIGHT HERE!"* and starts popping, while the other clone says *"Nope, keep pushing!"* Whichever clone guessed the true midpoint survives to `((q_accept))`!

**Major Theorem:** A language is a **Context-Free Language** (generated by a CFG) if and only if it is recognized by a **Nondeterministic Pushdown Automaton (NPDA)**!

---

## 4. Chomsky Normal Form & How Parsers Actually Work (CYK)

When you hit "Run" in a code editor, your computer doesn't clone itself magically like an NPDA. How does a real, deterministic computer check whether a length-$n$ string belongs to *any* Context-Free Grammar?

First, linguist and computer scientist **Noam Chomsky** proved a neat cleanup trick: **every** CFG (for strings other than $\varepsilon$) can be rewritten into **Chomsky Normal Form (CNF)**, where every single rule obeys one of just two ultra-clean templates:

1. $A \to BC$ (one variable splits into **exactly two** variables), OR
2. $A \to a$ (one variable turns into **one single** terminal character).
*(If $\varepsilon \in L$, we allow one extra rule $S \to \varepsilon$, and ensure $S$ never appears on any right-hand side.)*

Why is CNF so magical? Because every parse tree becomes a **strictly binary tree**!
- Every string of length $n \ge 1$ takes **EXACTLY $2n - 1$ derivation steps**! ($n - 1$ splits of type $A \to BC$ to create $n$ leaves, plus $n$ rules of type $A \to a$ to turn those $n$ leaves into characters!)

Even better, CNF unlocks the **CYK Algorithm** (named after Cocke, Younger, and Kasami), a classic **dynamic programming** parser that builds a pyramid table from the bottom up:

1. **Row 1 (substrings of length 1):** For each individual letter in the string, list every variable $A$ with a rule $A \to \text{letter}$.
2. **Row 2 (substrings of length 2):** For every adjacent pair, check if any rule $A \to BC$ matches a variable $B$ in the left letter and $C$ in the right letter.
3. **Row $k$ (substrings of length $k$):** Try every possible split point cutting the substring into a left piece and a right piece; if left can be built by $B$, right by $C$, and $A \to BC$ is a rule, put $A$ in the cell!
4. **Top Cell (length $n$):** If the start variable $S$ appears in the very top cell $\rightarrow$ **ACCEPT!** Otherwise **REJECT!**

How fast is CYK? There are about $n^2 / 2$ cells in the pyramid, and each cell tries up to $n$ split points, so it runs in **$O(n^3)$ time**—meaning **EVERY Context-Free Language can be decided cleanly and reliably by a normal deterministic algorithm!**

---

## 5. Breaking One Stack: Why $a^n b^n c^n$ Is NOT Context-Free

One stack crushed $0^n 1^n$ and balanced parentheses. Can a Pushdown Automaton handle *everything*?

Try this tiny tweak:

$$L_{abc} = \{ a^n b^n c^n : n \ge 0 \} = \{ \varepsilon, abc, aabbcc, aaabbbccc, \dots \}$$

Equal numbers of `a`s, then `b`s, then `c`s! Try running it on a cafeteria-tray stack:
- Read all the `a`s and push one tray for each `a`. (Awesome! Stack height = $n$.)
- Read the `b`s and pop one tray for each `b`. (Awesome! We verified the count of `a`s equals the count of `b`s!)
- Now the `c`s arrive... **UH-OH!** Your stack is completely EMPTY! Popping trays to verify the `b`s *erased* the number $n$, so you have zero memory left to check whether the `c`s match!

Sure enough, **$a^n b^n c^n$ is NOT a Context-Free Language!** Neither is the "copy language" $\{ww : w \in \{0, 1\}^*\}$ (repeating a string *in the same order* instead of reversed—remember stacks reverse things!).

### Intuition: The Pumping Lemma for Context-Free Languages

Remember how a too-long string in a DFA forced a repeated *state* (a loop) by the Pigeonhole Principle?

In a CFG, a sufficiently long string forces a **very tall parse tree**! By the Pigeonhole Principle again, if the tree is taller than the number of variables in the grammar, **some variable $A$ must repeat along a path from the root down to a leaf**:

```text
               S
             / | \
            /  A  \         <-- Outer A
           /  /|\  \
          u  v A y  z       <-- Inner A (same variable!)
               |
               x
```

Look what happens when you cut and paste that inner $A$-subtree! You can repeat the middle band $(v, y)$ **twice** ($u v^2 x y^2 z$), **three times** ($u v^3 x y^3 z$), or **delete it** ($u x z$)! Notice that you pump **TWO linked substrings ($v$ and $y$)** at the same time—just like $S \to 0S1$ adds `0` on the left and `1` on the right!

Now watch $a^p b^p c^p$ destroy every CFG!

<details><summary>Go Deeper: The Real Math Behind It</summary>

**The Pumping Lemma for Context-Free Languages:** If $L$ is a CFL, there exists a pumping length $p \ge 1$ such that every string $s \in L$ with $|s| \ge p$ can be split into **five** parts $s = u v x y z$ satisfying:

1. $|v x y| \le p$ (the outer repeating subtree cannot span more than $p$ characters),
2. $|v y| \ge 1$ (at least one of $v$ or $y$ is nonempty), and
3. For every $i \ge 0$, $u v^i x y^i z \in L$.

**Proof that $L_{abc} = \{a^n b^n c^n : n \ge 0\}$ is NOT context-free:**
Pick the string $s = a^p b^p c^p \in L_{abc}$. Look at the window $vxy$. Because $|vxy| \le p$, that window is **too short to touch BOTH an `a` AND a `c`** (there are $p$ full `b`s sitting between the last `a` and the first `c`!).

Therefore, the pumped pieces $v$ and $y$ can contain **at most TWO** of the three letters $\{a, b, c\}$—at least one letter is completely missing from $vy$! When we pump with $i = 2$ to get $u v^2 x y^2 z$, we add at least one character to at most two letter types while leaving the third letter type unchanged. The three counts are no longer equal—so $u v^2 x y^2 z \notin L_{abc}$! Contradiction!

</details>

---

## 6. The Full Chomsky Hierarchy: Four Concentric Worlds of Computation

In 1956, Noam Chomsky mapped the entire landscape of formal languages into **four nested levels**, numbered backwards from **Type 3** (simplest) out to **Type 0** (most powerful). Every level strictly contains the one inside it:

$$\text{Type 3 (Regular)} \subset \text{Type 2 (Context-Free)} \subset \text{Type 1 (Context-Sensitive)} \subset \text{Type 0 (Recursively Enumerable)}$$

```text
+-----------------------------------------------------------------------+
|  TYPE 0: Recursively Enumerable  [ Turing Machines ]                  |
|    Unlimited read/write tape!   (e.g., valid halting computations)    |
|  +-----------------------------------------------------------------+  |
|  |  TYPE 1: Context-Sensitive    [ Linear Bounded Automata (LBA) ] |  |
|  |    Read/write tape bounded to input length!  (e.g., a^n b^n c^n)|  |
|  |  +-----------------------------------------------------------+  |  |
|  |  |  TYPE 2: Context-Free      [ Pushdown Automata (NPDA) ]   |  |  |
|  |  |    Finite control + 1 stack!   (e.g., 0^n 1^n, math, HTML)|  |  |
|  |  |  +-----------------------------------------------------+  |  |  |
|  |  |  |  TYPE 3: Regular        [ Finite Automata (DFA/NFA) ]  |  |  |
|  |  |  |    Fixed finite memory!  (e.g., ends in 101, mod 3) |  |  |  |
|  |  |  +-----------------------------------------------------+  |  |  |
|  |  +-----------------------------------------------------------+  |  |
|  +-----------------------------------------------------------------+  |
+-----------------------------------------------------------------------+
```

Look closely at **Type 1 (Context-Sensitive Languages)**—the bridge between stacks and full computers!
- A **Context-Sensitive Grammar** lets a rule look at its neighbors ($x A y \to x \beta y$ with $|\beta| \ge 1$)—equivalently, general non-shrinking rules $\alpha \to \beta$ where the string **never shrinks** ($|\alpha| \le |\beta|$), with the standard exception $S \to \varepsilon$ allowed when $\varepsilon \in L$ (provided $S$ never appears on any right-hand side).
- Its matching machine is a **Linear Bounded Automaton (LBA)**: a read/write tape machine (a preview of Chapter 08's Turing Machine!) whose head is **walled in** so it can only write inside the exact same squares originally occupied by the input string!
- Can an LBA recognize $a^n b^n c^n$? **Easily!** Sweep back and forth across the tape crossing off one `a`, one `b`, and one `c` on each pass—zero extra tape needed!

Here is your master cheat sheet comparing all four levels of the Chomsky Hierarchy:

| Level | Language Class | Machine Model | Memory Power | Classic Example IN | Classic Example OUT |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **Type 3** | Regular | Finite Automaton (DFA / NFA) | Fixed constant memory | Ends in `101`, divisible by 3 | $0^n 1^n$, balanced `(( ))` |
| **Type 2** | Context-Free | Nondeterministic PDA | One unbounded LIFO stack | $0^n 1^n$, palindromes $ww^R$, HTML | $a^n b^n c^n$, copy language $ww$ |
| **Type 1** | Context-Sensitive | Linear Bounded Automaton | Read/write tape of size $O(n)$ | $a^n b^n c^n$, $ww$ | Some decidable huge-space & halting problems |
| **Type 0** | Recursively Enumerable | Turing Machine | Unlimited read/write tape | Every algorithmically verifiable problem! | Non-halting / uncomputable problems (Ch 09!) |

*(Want to feel the boundary in action? Jump back to **Chapter 06's DFA Simulator** to explore Type 3, and then head into **Chapter 08's Turing Machine Simulator** next to test Type 0 live on your screen!)*

---

## Common Traps (Myth Busters)

> **Myth 1: "Since NFAs and DFAs have the same power, Nondeterministic PDAs and Deterministic PDAs must have the same power too."**
> **Reality:** False! For finite automata, Subset Construction collapses nondeterminism away because there are only finitely many states to track. With an *infinite* stack, two different clones can build completely different stacks simultaneously, and a single deterministic stack cannot track both at once! That is why unmarked palindromes $\{ww^R\}$ can be recognized by an NPDA (and generated by a CFG), yet NO Deterministic PDA can recognize them.

> **Myth 2: "Every Context-Free Grammar can be made unambiguous if you just rewrite the rules cleverly enough."**
> **Reality:** Usually yes—like fixing `2 + 3 * 4` with precedence layers `E`, `T`, `F`—but NOT ALWAYS! Some Context-Free Languages are **inherently ambiguous**, meaning *every* possible CFG that generates them must have at least one string with two different parse trees. (And even wilder: as we'll appreciate after Chapter 09, there is no general algorithm that can take an arbitrary CFG and automatically check whether it is ambiguous!)

---

## Check Yourself

<!-- QUIZ_START -->
### Q1: Why is the simple arithmetic grammar $E \to E + E \text{ } | \text{ } E * E \text{ } | \text{ } \text{num}$ considered ambiguous?
- [ ] Because it cannot generate numbers bigger than 9.
- [x] Because a single expression like `2 + 3 * 4` has two different parse trees, producing two different meanings (`20` vs `14`).
- [ ] Because it uses recursion, and recursive grammars are always invalid.
- [ ] Because it has no terminal symbols.
> **Hint:** Remember Tree A and Tree B for `2 + 3 * 4`!
> **Explanation:** A grammar is ambiguous when at least one string in its language has more than one distinct parse tree (or leftmost derivation). Without separate precedence variables (`E`, `T`, `F`), `2 + 3 * 4` can be grouped as either `(2 + 3) * 4` or `2 + (3 * 4)`.

### Q2: Which language can be recognized by a Nondeterministic PDA (NPDA), but NOT by any Deterministic PDA (DPDA)?
- [ ] Strings ending in `101`
- [ ] Marked palindromes $\{w \text{#} w^R : w \in \{0, 1\}^*\}$
- [x] Unmarked even-length palindromes $\{w w^R : w \in \{0, 1\}^*\}$
- [ ] Triple-matched strings $\{a^n b^n c^n : n \ge 0\}$
> **Hint:** One of these is Regular, one has a center signpost, one needs to guess the midpoint, and one isn't Context-Free at all!
> **Explanation:** Unmarked even palindromes $\{w w^R\}$ require guessing where the first half ends and the second half begins without erasing the stack prematurely—something an NPDA can do via nondeterministic branching, while a DPDA cannot. (Meanwhile, $a^n b^n c^n$ cannot be recognized by *either* type of PDA!)

### Q3: Where does the language $L = \{a^n b^n c^n : n \ge 0\}$ first appear in the Chomsky Hierarchy?
- [ ] Type 3 (Regular Languages)
- [ ] Type 2 (Context-Free Languages)
- [x] Type 1 (Context-Sensitive Languages)
- [ ] It is outside the Chomsky Hierarchy completely
> **Hint:** A single stack cannot match three equal blocks, so it sits one ring outside Context-Free!
> **Explanation:** The Pumping Lemma for CFLs proves $a^n b^n c^n$ is NOT Context-Free (Type 2), because any window of length $\le p$ can touch at most two of the three letter blocks. However, a Linear Bounded Automaton (Type 1) easily recognizes it by sweeping across the input and crossing off matching triples `(a, b, c)`.
<!-- QUIZ_END -->

---

## Chapter Recap & What's Next

- **Context-Free Grammars (CFGs):** Rewrite rules like $S \to 0S1 \text{ } | \text{ } \varepsilon$ capture arbitrarily deep nesting (math formulas, HTML, code). Removing **ambiguity** ensures every expression has one unique parse tree and meaning.
- **Pushdown Automata (PDAs):** Finite automata upgraded with one unbounded LIFO stack. Unlike DFAs/NFAs, **NPDAs are strictly stronger than DPDAs** (for example, on unmarked palindromes $ww^R$).
- **Chomsky Normal Form & CYK:** Any CFG can be standardized into binary rules ($A \to BC$ and $A \to a$), letting the $O(n^3)$ CYK dynamic programming table parse any Context-Free Language deterministically.
- **The Single-Stack Limit:** One stack destroys counts when popped, so $a^n b^n c^n$ breaks the CFL Pumping Lemma and requires stepping up to **Type 1 (Context-Sensitive / LBA)**.
- **The Chomsky Hierarchy:** $\text{Type 3 (Regular)} \subset \text{Type 2 (Context-Free)} \subset \text{Type 1 (Context-Sensitive)} \subset \text{Type 0 (Recursively Enumerable)}$.

**What's Next:** What happens when we knock down the walls of the tape—giving our machine an **unlimited** strip of paper it can read, write, erase, and travel across in both directions? Welcome to **Part IV** and **Chapter 08**: **Alan Turing's 1936 Turing Machine**, the birth of software, Alonzo Church's Lambda Calculus, and the ultimate definition of what "computation" even means!
