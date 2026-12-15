# TableFilling

## What it does

`TableFilling` ([table_filling.py](../table_filling.py)) takes a `DFA` and works out which states are equivalent, the same way the Lesson 2.2.3 slides do it on paper. It then either builds the minimized DFA or decides whether two DFAs are equivalent.

It works **backward, one round at a time**. It does not check every pair again and again until nothing changes, which is what most online versions do. Each round looks only at the pairs marked in the round before. For each of them, it asks which unmarked pairs lead into it. That is why the output has lines like `[q0, q3]: [q0, q2], [q1, q2]`, and why the rounds match the slides.

## When to reach for it

- **How it's used:** `main.py` creates it, calls `run()` to do and print every step, then calls `showResult()`. The tests call `run(show=False)` and read the recorded steps instead.
- **Reach for this when** you need the steps or the answer of the table-filling algorithm. To read a DFA from a file, use [main.py](main.md) instead. For a single state or a transition, use [State and DFA](state-and-dfa.md).

## The steps, in the slides' words

| Slide step | Method | What it keeps |
|---|---|---|
| 1. Remove the unreachable states | `removeUnreachable()` | `removed`: the dropped names. `order`: the states left, in table order |
| Basis: accepting vs non-accepting | `basis()` | `basisPairs`, each marked as step `0` in `marked` |
| Recursion, one round | `nextRound()` | adds one list of `(pair, [found pairs])` to `rounds`, and marks the found pairs as step `1`, `2`, … |
| Repeat until a round finds nothing | `run()` | stops after the first round where every line is `None` |
| Non-distinguishable pairs are equivalent | `equivalentPairs()`, `equivalentBlocks()` | the unmarked pairs, and the groups of states they form |
| Partial DFA | `minimize()` | a new `DFA` whose states are the blocks, merged ones named `[q3,q4,q5]` |
| Renamed states | `minimize(renamed=True)` | the same DFA, renumbered in row order by `newNames()` (`q0, q1, q2, [q3,q4,q5]` → `q0, q1, q2, q3`; `A, [B,H], C, F` → `A, B, C, D`) |
| Equivalence of two DFAs | `areEquivalent()` | `True` if the pair of start states is unmarked |

## The round, in plain words

`marked` is the table. It maps each marked pair to the step that marked it: `0` for the basis, `1` for round 1, and so on. A pair missing from `marked` is a blank cell.

In round *n*, `nextRound()` collects the pairs marked in step *n − 1*, in table order: by column, then by row. That is the order the slides list them in. For each of those destination pairs, `sourcePairs()` goes through every still-blank pair `[p, q]` and every symbol `a`. If `δ(p, a)` and `δ(q, a)` land exactly on the destination pair, then `[p, q]` is found and gets marked straight away.

Because it is marked straight away, the next destination in the same round sees it as already marked. So a pair is listed only once, under the first pair that found it.

**Pair** is the word the code thinks in. A pair is always written in table order (`pair(p, q)` puts the earlier state first), so `[q0, q3]` and `[q3, q0]` are the same cell.

## Common questions

**Why does `contains_110_v1_v2.txt` take 5 rounds when slide 30 finishes in 4?**
Slide 28 marks `[q2, r2]` one round early. It can only be found from `[q2, r1]`, and `[q2, r1]` is itself first found in round 1. Following the stated rule, `[q2, r2]` is found in round 2, and the last pair `[q0, r0]` in round 4. The verdict is the same: not equivalent, and only `q3` and `r3` are equivalent.

**Why does Lesson Exercise 9 give `F` instead of the textbook's `{D, F}`?**
D has no arrows coming into it. Step 1 removes it before the table is drawn, as the slides do. The textbook (HMU Fig. 4.8) keeps it.

**What do `X` and `x` mean in the printed table?**
`X` means marked in the latest step, and `x` means marked earlier. They stand in for the slides' black X and grey X.

**Why aren't unreachable states marked as distinguishable instead?**
Table filling only compares how states behave. It does not know whether a state can be reached. A state that can never be reached would survive as a useless extra state, and the result would no longer be the smallest DFA. That is why the slides remove such states first.

## It's working if

- Every round printed by `python3 main.py machines/contains_110.txt` matches slides 13–16 line by line.
- `python3 -m unittest discover tests -v` passes. Those tests check every round of the slide examples.
- The last round printed always ends with "No new distinguishable pairs. The table is done."

## Where it fits

It is the middle step of the chain: file → [main.py](main.md) builds a [DFA](state-and-dfa.md) → `TableFilling` → printed result. The [tests](tests.md) check it against the course's answers. For the whole picture, see the [README](../README.md).
