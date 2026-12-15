# CMSC141 Table-Filling Algorithm

Code implementation of the Table-Filling Algorithm (CMSC 141): DFA minimization and DFA equivalence, following the Lesson 2.2 / 2.2.3 method.

## Files

| File | What it does |
|---|---|
| `table_filling.py` | The classes: `State`, `DFA`, and `TableFilling` (the algorithm, step by step) |
| `main.py` | Reads a DFA table from a file or from the terminal and runs the algorithm |
| `machines/` | Example DFAs from the slides and lesson exercises (`Defense.txt` is a blank template) |
| `tests/` | Unit tests that check every step against the course's answers |
| `docs/` | Documentation |

## Run

From a file:

```
python3 main.py machines/contains_110.txt
```

Or type the DFA in the terminal: run it without a file, type the table one row per line (same format as below), and press Enter on an empty line. It then offers to save what you typed as a new file in `machines/` (it never overwrites an existing file); press Enter to skip.

```
python3 main.py
```

## Tests

```
python3 -m unittest discover tests -v
```

## Input file format

The file is the transition table as the slides write it:

```
DFA    0   1
-> q0  q0  q1
q1     q0  q2
* q3   q3  q4
```

- The first line is `DFA` followed by the input symbols.
- Each row is a state: `->` marks a start state, `*` marks a final state, then the state's name, then the next state for each symbol in the order of the first line.
- One start state: minimize the DFA. Two start states: the file holds two DFAs and the program tests if they are equivalent.
- `#` starts a comment.

## Method

1. Remove the unreachable states. They are left out of the table.
2. Table-filling algorithm on a lower-triangular table.
   - Basis: every accepting / non-accepting pair is distinguishable.
   - Recursion (one round at a time): for each pair marked in the previous round, find the unmarked pairs whose transitions on the same symbol land on that pair, and mark them.
   - Stop when a whole round marks nothing new.
3. Non-distinguishable (unmarked) pairs are equivalent states.
   - Minimization: equivalent states merge into one block. The start block holds the original start state; a block is final if it holds a final state.
   - Equivalence of two DFAs: one table over both DFAs; the DFAs are equivalent if their start states are equivalent.

## Sample output

Part of `python3 main.py machines/contains_110.txt`:

```
Round 2: If the destination pair is distinguishable, the source pairs with the same transition are also distinguishable.
  [q0, q2]: None
  [q1, q2]: [q0, q1]

    q0  q1  q2  q3  q4
q1  X
q2  x   x
q3  x   x   x
q4  x   x   x
q5  x   x   x

Round 3: If the destination pair is distinguishable, the source pairs with the same transition are also distinguishable.
  [q0, q1]: None
  No new distinguishable pairs. The table is done.

3. Non-distinguishable pairs are equivalent states.
  [q3, q4], [q3, q5], [q4, q5]
  Therefore q3, q4, and q5 are equivalent.

Partial DFA (combine equivalent states):
"M-DFA"       0           1
-> q0         q0          q1
q1            q0          q2
q2            [q3,q4,q5]  q2
* [q3,q4,q5]  [q3,q4,q5]  [q3,q4,q5]

Renamed states:
M-DFA  0   1
-> q0  q0  q1
q1     q0  q2
q2     q3  q2
* q3   q3  q3
```

## Notes

- The minimized DFA is printed twice: the partial DFA keeps each merged block as `[q3,q4,q5]`, then the renamed table numbers the states again in row order (`q0, q1, q2, q3`; letter names become `A, B, C, …`).
- Unreachable states are removed first, so they never appear in the table or the result.
- Incomplete DFAs are rejected: every state needs one next state for each symbol, and every next state needs its own row.
- In the printed table, `X` = marked this step, `x` = marked earlier (the slides use a black X and a grey X).
- Slide 28 (`contains_110_v1_v2.txt`) marks [q2, r2] one round early (it is found from [q2, r1], which is itself only found in round 1). Following the stated rule, [q2, r2] is found in round 2 and [q0, r0] in round 4 instead of 3. The final answer is the same.
