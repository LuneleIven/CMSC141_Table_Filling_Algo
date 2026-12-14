# Hopcroft, Motwani & Ullman (3rd ed., 2006), Section 4.4: the table-filling algorithm

**Primary source.** All page and figure numbers below were checked directly against a scanned copy of the 3rd edition. The copyright page reads "3rd ed.", ISBN 0-321-45536-3, LoC 2006, (c) 2007 Pearson. The copy is hosted at https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf (cited as [HMU3]). Section 4.4 runs from p. 155 to p. 166. The text is paraphrased here, and only short phrases are quoted.

**Fig. 4.8 DFA, reconstructed from the figure (p. 156) and checked against every transition the prose mentions.** Alphabet {0,1}. Start state A. The only accepting state is C.

| state | on 0 | on 1 |
|---|---|---|
| ->A | B | F |
| B | G | C |
| *C | A | C |
| D | C | G |
| E | H | F |
| F | C | G |
| G | G | E |
| H | G | C |

---

## 1. Definitions: equivalent and distinguishable states

### Takeaway
States p and q are *equivalent* when, for every input string w, δ-hat(p,w) is accepting if and only if δ-hat(q,w) is accepting. They are *distinguishable* when at least one string w sends exactly one of them to an accepting state. The definition depends only on whether the end states accept. They need not be the same state.

### Cited Findings
- Section 4.4.1, "Testing Equivalence of States", begins on p. 155. Its stated goal is to find when two distinct states p and q can be replaced by a single state that behaves like both. — [HMU3, p. 155](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Equivalence is defined by a single bullet: for all input strings w, δ-hat(p,w) is an accepting state *if and only if* δ-hat(q,w) is an accepting state. — [HMU3, p. 156](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- HMU stress, with italics, that they do *not* require δ-hat(p,w) and δ-hat(q,w) to be the *same* state. Both must accept or both must reject. — [HMU3, p. 156](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Two states that are not equivalent are *distinguishable*. p is distinguishable from q when at least one w makes one of δ-hat(p,w), δ-hat(q,w) accepting and the other not. — [HMU3, p. 156](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Example 4.18 (Fig. 4.8):
  - ε distinguishes C from G, because C accepts and G does not.
  - A and G are not separated by ε, 0 or 1, but 01 separates them: δ-hat(A,01)=C and δ-hat(G,01)=E.
  - A and E are equivalent. On 1 both go to F. On 0 they go to B and H, and B and H have identical transitions (0->G, 1->C).
  — [HMU3, pp. 156-157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- An implementation should define "distinguishable" on unordered pairs {p,q}, because HMU always write the pair as a set. Equivalence is a property of the language each state accepts, not of where the paths end.

### Gaps
- None for this question.

---

## 2. Exact basis and induction rules

### Takeaway
HMU call the method the *table-filling algorithm* and describe it as a "recursive discovery of distinguishable pairs" in a DFA A=(Q,Σ,δ,q0,F). There is one basis rule (accepting vs. nonaccepting) and one induction rule (some symbol leads to a known distinguishable pair).

### Cited Findings
- Framing: we try hard to find distinguishable pairs. Any pair we fail to find distinguishable is equivalent. This is proved as Theorem 4.20. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **BASIS (close paraphrase).** If p is an accepting state and q is nonaccepting, then the pair {p,q} is distinguishable. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **INDUCTION (close paraphrase).** Let p and q be states such that, for some input symbol a, r = δ(p,a) and s = δ(q,a) are a pair already known to be distinguishable. Then {p,q} is distinguishable. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Justification given in the book: some w distinguishes r from s, so the string aw distinguishes p from q, because δ-hat(p,aw) and δ-hat(q,aw) are the same pair as δ-hat(r,w) and δ-hat(s,w). — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Theorem 4.20.** If the table-filling algorithm does not distinguish two states, they are equivalent. The proof is by a minimal "bad pair":
  - Take a distinguishable but unmarked pair {p,q} whose shortest distinguishing string w = a1...an is as short as any such string.
  - w is not ε, because the basis would have marked the pair. So n >= 1.
  - Let r=δ(p,a1) and s=δ(q,a1). The pair {r,s} is distinguished by the shorter string a2...an, so it is not bad and must be marked.
  - The induction rule would then mark {p,q}, which is a contradiction.
  — [HMU3, p. 158](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- The induction rule uses δ (single symbols), not δ-hat. One step looks at one symbol a. Longer strings come from chaining steps.
- The rule includes a = any symbol in Σ. A pair is marked as soon as *one* symbol leads to a marked pair. Other symbols do not need to be checked.
- If both successors are the same state (r = s), the pair {r,s} is not a pair of distinct states and can never be marked. This is why A and E both going to F on 1 gives no evidence.

### Gaps
- HMU never state whether a "pair" may contain the same state twice. The table has no diagonal, so in practice only distinct states are compared.

---

## 3. Table layout and the Fig. 4.8 / Fig. 4.9 walkthrough

### Takeaway
Fig. 4.9, "Table of state inequivalences", is a lower-triangular staircase. Rows are labeled B to H from top to bottom, and columns A to G from left to right. An "x" marks a distinguishable pair. A blank cell marks an equivalent pair. The final table leaves exactly three cells blank: {A,E}, {B,H} and {D,F}.

### Cited Findings
- Layout of Fig. 4.9 (read from the page image): the row labels B, C, D, E, F, G, H run down the left, and the column labels A, B, C, D, E, F, G run along the bottom. Row X has a cell for each column that comes before X alphabetically, so row B has 1 cell and row H has 7. There is no diagonal and no upper triangle. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- The text says an x marks a distinguishable pair, and that the blank squares are the pairs "found equivalent". Initially there are no x's. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Final contents of Fig. 4.9 (row: columns marked x):
  - B: A
  - C: A, B
  - D: A, B, C
  - E: B, C, D (A is blank)
  - F: A, B, C, E (D is blank)
  - G: A, B, C, D, E, F
  - H: A, C, D, E, F, G (B is blank)
  — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Basis step: C is the only accepting state, so every pair that contains C gets an x. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Example of an inductive step: {C,H} is distinguishable, and on 0 E goes to H while F goes to C. So {E,F} is distinguishable. — [HMU3, p. 157](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Every x except those for {A,G} and {E,G} is found by checking whether, on 0 or on 1, exactly one state of the pair goes to C. {A,G} and {E,G} are found "on the next round": on 1, A and E go to F, G goes to E, and {E,F} is already marked. After that nothing more can be marked. — [HMU3, pp. 157-158](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Why the blanks stay blank:
  - {A,E}: on 0 they go to {B,H}, which is not marked. On 1 both go to F.
  - {B,H} and {D,F}: each pair has identical transitions on 0 and identical transitions on 1.
  — [HMU3, p. 158](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Start state of Fig. 4.8:** A, shown by the "Start" arrow into A. C is the only accepting state (double circle). — [HMU3, p. 156](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Independent re-run by this researcher, using the transition table above and synchronous rounds:
  - Round 0 (basis): the 7 pairs containing C.
  - Round 1: AB, AD, AF, AH, BD, BE, BF, BG, DE, DG, DH, EF, EH, FG, FH, GH (16 pairs).
  - Round 2: AG, EG.
  - Round 3: nothing new.
  - Unmarked: AE, BH, DF.
  This agrees with HMU's narrative and Fig. 4.9. (Own computation from [HMU3](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf) data.)

### Inferences
- To match HMU's figure, students should draw rows for states 2..n and columns for states 1..n-1, both in the same order, with the row labels on the left and the column labels at the bottom.
- HMU use a plain "x" with no round numbers. Many instructors write the round number (or the witness symbol) in the cell instead. That is an addition to HMU, not a different algorithm.

### Gaps
- None found. The figure itself was checked visually.

---

## 4. Rounds vs. arbitrary-order fixpoint, and the O(n^2) variant

### Takeaway
The rules themselves allow marks in any order, and Theorem 4.20 only needs the induction to be applied until nothing changes. The worked example and the first complexity bound do speak of **rounds**. HMU then describe an **O(n^2)** variant in prose. Each pair {r,s} gets a list of the pairs {p,q} that "depend on" it, meaning pairs that go to {r,s} on some symbol. Marking {r,s} propagates through its list using a queue. This is exactly "for each newly marked pair, find the pairs that lead into it".

### Cited Findings
- The rules are stated as a "recursive discovery", and the proof of Theorem 4.20 says only that the inductive part will not stop until it has inferred {p,q}. No order is required. — [HMU3, pp. 157-158](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Rounds in the example: {A,G} and {E,G} "are shown distinguishable on the next round". — [HMU3, p. 158](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- The naive bound is stated in rounds:
  - There are n(n-1)/2 pairs.
  - One round looks at every pair to see whether a successor pair is marked, which takes O(n^2).
  - The algorithm stops after a round that adds no x, so there are at most O(n^2) rounds.
  - The total is therefore O(n^4).
  — [HMU3, p. 160](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **The O(n^2) variant (paraphrased from p. 160):**
  1. For each pair {r,s}, keep a list of the pairs {p,q} that "depend on" {r,s}. If {r,s} is distinguishable, then so is {p,q}.
  2. Build the lists by examining each pair {p,q}. For each input symbol a, put {p,q} on the list of {δ(p,a), δ(q,a)}.
  3. Whenever {r,s} is found distinguishable, go down its list. Mark each pair that is not yet marked, and put it on a **queue** of pairs whose lists must also be checked.
  4. Total work is proportional to the sum of the list lengths. Each list member is examined once, the first and last time its owner is processed. With a constant alphabet, each pair sits on O(1) lists, and there are O(n^2) pairs. The total is O(n^2).
  — [HMU3, p. 160](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- The references note that the most efficient minimization algorithm is Hopcroft's O(n log n) algorithm (1971). HMU cite it but do not present it. Moore (1956) and Huffman (1954) are cited as the original minimization algorithms. — [HMU3, p. 167, "References for Chapter 4"](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- The lists are **reverse (predecessor) pair-edges**: list[{r,s}] = { {p,q} : there is an a with {δ(p,a), δ(q,a)} = {r,s} }. So yes, the efficient version is "for each newly marked pair, find the pairs that lead into it", processed as a worklist.
- The book does not say outright that the basis pairs start the queue. To get the full result, every pair marked by the basis must have its list processed, by putting the basis pairs on the queue first. This is an implementation detail inferred from the text.
- A pair {p,q} whose successors on some symbol are a single state (δ(p,a) = δ(q,a)) adds no list entry for that symbol.
- The rounds view (synchronous: each round uses only marks from earlier rounds) reproduces HMU's "next round" wording exactly. A sweep that updates the table in place may reach the same final table in fewer passes. Only the round in which a pair gets marked can differ, never the final table.

### Gaps
- HMU give no pseudocode, only the prose above. Whether pairs are stored ordered or unordered on the lists is left open. Unordered (normalized) storage matches the {p,q} notation.

---

## 5. Testing equivalence of regular languages (Fig. 4.10 / 4.11)

### Takeaway
Section 4.4.2: convert both representations to DFAs, view their disjoint union as one DFA, run table filling, and accept "L = M" if and only if the two original start states are not distinguishable. The worked example is **Fig. 4.10**, two DFAs for ε + (0+1)*0, with result table **Fig. 4.11**.

### Cited Findings
- Method: build one DFA whose states are the union of both DFAs' states. It technically has two start states, but the start state does not matter for state equivalence, so make any state the lone start state. Then test whether the two original start states are equivalent. If they are, L = M. Otherwise L != M. — [HMU3, p. 159](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Example 4.21 / Fig. 4.10, read from the page image:
  - First DFA: start A, accepting A. A has 0->A, 1->B. B has 0->A, 1->B.
  - Second DFA: start C, accepting C and D. C has 0->D, 1->E. D has 0->D, 1->E. E has 0->C, 1->E.
  - Both accept ε and every string ending in 0, that is, ε + (0+1)*0.
  — [HMU3, p. 159](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Fig. 4.11 has rows B to E and columns A to D. The x's are exactly the accepting-vs-nonaccepting pairs: AB, BC, BD, AE, CE, DE. The induction adds nothing. The equivalent pairs are {A,C}, {A,D}, {C,D} and {B,E}. Example: {A,D} cannot be marked because on 0 each goes to itself and on 1 they go to {B,E}, which is unmarked. A and C, the two start states, are equivalent, so the languages are equal. — [HMU3, pp. 159-160](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- The two DFAs must use the same alphabet and have disjoint state names. Fig. 4.10 uses A-B and C-E.

### Gaps
- None.

---

## 6. Minimization: unreachable states, blocks, construction, Theorems 4.23 / 4.24 / 4.26

### Takeaway
Section 4.4.3:
1. Eliminate states unreachable from the start state.
2. Partition the remaining states into blocks of mutually equivalent states. This works because equivalence is transitive (Thm 4.23) and the blocks form a partition (Thm 4.24).
3. Use the blocks as the states of the new DFA, with transitions block-to-block, the start block containing q0, and the accepting blocks being those that contain accepting states.

Theorem 4.26 and Section 4.4.4 show the result cannot be beaten and is unique up to renaming.

### Cited Findings
- First statement of the algorithm (p. 160-161): (1) eliminate any state that cannot be reached from the start state, (2) partition the remaining states into blocks so that states in the same block are equivalent and no two states from different blocks are equivalent. — [HMU3, pp. 160-161](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Example 4.22: the partition for Fig. 4.8 is ({A,E}, {B,H}, {C}, {D,F}, {G}). For Fig. 4.10 it is ({A,C,D}, {B,E}), which shows a block can have more than two states. — [HMU3, p. 161](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Theorem 4.23:** equivalence of states is transitive. The proof is by contradiction. Suppose {p,q} and {q,r} are equivalent but some w separates p and r. Then q's behavior on w separates it from either p or r. — [HMU3, p. 161](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Theorem 4.24:** the blocks "q plus every state equivalent to q" form a partition. Each state is in exactly one block, all members of a block are equivalent, and states in different blocks are not equivalent. — [HMU3, pp. 161-162](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Second, more compact statement of the minimization algorithm for A=(Q,Σ,δ,q0,F):
  1. Use table filling to find all equivalent pairs.
  2. Partition Q into blocks of mutually equivalent states.
  3. Build B with the blocks as states. For a block S and a symbol a, there is a single block T containing δ(q,a) for every q in S, so set γ(S,a)=T. (If two members went to different blocks, those members would be distinguishable.)
     - (a) The start state is the block containing q0.
     - (b) The accepting states are the blocks containing accepting states. A block is never mixed, since accepting and nonaccepting states are always distinguishable.

  The same block may be generated from several states but appears only once in the partition. — [HMU3, p. 162](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Note: this compact 3-step version on p. 162 does *not* repeat the "remove unreachable states" step. That step appears only in the earlier statement on p. 160. — [HMU3, pp. 160-162](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Theorem 4.26 / Section 4.4.4:** the minimized M has as few states as any DFA equivalent to A. The proof:
  - Run state distinguishability on M together with a hypothetical smaller N.
  - The two start states are indistinguishable, and successors of indistinguishable states are indistinguishable.
  - Every state of M is reachable, so each one is indistinguishable from some state of N.
  - By pigeonhole, two states of M would then be equivalent, which is a contradiction.

  The minimum DFA is also unique up to renaming of states. — [HMU3, pp. 163-165](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- **Why unreachable states must go:** the minimality proof relies on "Neither M nor N could have an inaccessible state", so that every state of M is reached by some string a1...ak, which then maps it to a state of N. — [HMU3, p. 164](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- A sidebar ("Minimizing the States of an NFA", Fig. 4.13) warns that grouping equivalent states does not minimize NFAs. — [HMU3, p. 164](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- Unreachable states matter because table filling compares *languages from each state* and ignores reachability. An unreachable state that is not equivalent to any reachable state would survive as its own block, and the "minimized" DFA would have an extra, useless state. Removing it before (or after) partitioning fixes this. The book's p. 164 argument needs every state reachable.
- **Subtlety in HMU's own example:** in Fig. 4.8, state **D has no incoming transitions**, so it is unreachable from A. (Every transition target in the table above is one of A, B, C, E, F, G, H.) HMU nevertheless keep D in Examples 4.19, 4.22 and 4.25, and the minimized Fig. 4.12 has a block "D,F". Strictly applying step 1 removes D first. The result is still 5 states, with blocks {A,E}, {B,H}, {C}, {F}, {G}, and differs only in the label {F} vs. {D,F}. A student whose instructor removes unreachable states first should expect a row/column for D to be missing from the table, with the same final automaton otherwise. The text never comments on D being unreachable.

### Gaps
- No HMU text explicitly discusses D's unreachability. The observation above is this researcher's own, from the transition table.

---

## 7. Dead/trap states and partial transition functions

### Takeaway
HMU's formal DFA has a **total** δ: exactly one transition for every state and symbol. Section 4.4 assumes this, since the induction rule evaluates δ(p,a) for every a. A sidebar in Chapter 2 allows "DFAs" with missing transitions as an informal shorthand, completed by adding a **dead state**.

### Cited Findings
- Sidebar "Dead States and DFA's Missing Some Transitions":
  - The formal definition gives every state a transition on every input symbol to exactly one state.
  - It is sometimes convenient to let the automaton "die" instead.
  - A dead state is a nonaccepting state that goes to itself on every symbol.
  - Any automaton with at most one transition per state and symbol can be completed by adding a dead state and sending every missing transition to it.
  - The book "sometimes" calls an automaton a DFA if it has *at most* one transition per state and symbol.
  — [HMU3, p. 67, Section 2.3](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- The formal DFA definition lists a transition function taking a state and an input symbol and returning a state. — [HMU3, Section 2.2.1](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- To match HMU, complete partial DFAs with an explicit dead state before table filling. The dead state is nonaccepting, so the basis separates it from every accepting state. It ends up equivalent to any other state whose language is empty, for example another trap state.
- Section 4.4 says nothing about partial δ. Its examples (Figs. 4.8, 4.10, 4.14, 4.15) are all total.

### Gaps
- There is no explicit statement inside Section 4.4 about partial transition functions or dead states.

---

## 8. Minimized result for the A..H DFA (Fig. 4.8, start A, accepting C)

### Takeaway
Fig. 4.12 shows the 5-state minimum DFA with blocks {A,E}, {B,H}, {C}, {D,F} and {G}. The start state is {A,E} and the only accepting state is {C}.

### Cited Findings
- Example 4.25: the start state is {A,E} because A was the start state, and the only accepting state is {C}. Explicit transitions given: {A,E} goes to {B,H} on 0 and to {D,F} on 1, because both A and E go to F on 1. The fact that neither goes to D does not matter. — [HMU3, p. 163](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)
- Full transitions of Fig. 4.12, read from the page image and consistent with the table above:

| block | on 0 | on 1 |
|---|---|---|
| ->{A,E} | {B,H} | {D,F} |
| {B,H} | {G} | {C} |
| *{C} | {A,E} | {C} |
| {D,F} | {C} | {G} |
| {G} | {G} | {A,E} |

  — [HMU3, p. 163, Fig. 4.12](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- In the minimized DFA, {D,F} is reachable (from {A,E} on 1), even though D itself was unreachable in Fig. 4.8. If D is dropped first, the block is just {F}, with the same transitions.

### Gaps
- The exercises in Section 4.4.5 (Figs. 4.14 and 4.15, with start states A and A, and accepting states D and C/F/I respectively) were not worked here. Solutions are only partly published on Ullman's site, which refused connections (ECONNREFUSED) when this researcher tried to reach it.

---

## Edition notes

### Takeaway
The material in Section 4.4 appears to be carried over unchanged in substance from the 2nd edition (2001) into the 3rd edition. The 3rd edition mainly added Gradiance-linked exercises. The 1979 1st edition (Hopcroft & Ullman) presented minimization in Ch. 3 in a different style.

### Cited Findings
- The 3rd edition's preface names online Gradiance homework as its new feature and thanks readers for 2nd-edition errata. — [HMU3, preface](https://hep.tsinghua.edu.cn/~liwj/hopcroft_english.pdf)

### Inferences
- Section, figure and example numbers (4.4, Figs. 4.8-4.12, Examples 4.18-4.25, Theorems 4.20, 4.23, 4.24, 4.26) are believed to match the 2nd edition. This could not be verified against a 2nd-edition copy.

### Gaps
- No 2nd- or 1st-edition text was checked directly. The companion site http://infolab.stanford.edu/~ullman/ialc.html could not be reached (connection refused), so errata for Section 4.4 were not checked.
