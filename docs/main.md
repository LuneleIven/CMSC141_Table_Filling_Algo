# main.py

## What it does

[main.py](../main.py) reads a DFA table from a text file, checks that it is a complete DFA, and runs the table-filling algorithm on it, printing every step. The file is typed exactly like the slide tables (`-> q0 q0 q1`, `* q3 q3 q4`), so a DFA handed out at the defense can be copied in cell for cell.

It **rejects** a table that isn't a complete DFA, instead of quietly fixing it. A missing transition does not get an added dead state, because a hidden extra state would make the printed table differ from the instructor's.

## When to reach for it

- **How it's used:** run from the terminal, `python main.py machines/contains_110.txt`. The tests call its `parseDFA()` directly.
- **Reach for this when** you have a DFA in a file and want the full worked answer. To change how the algorithm marks pairs, edit [TableFilling](table-filling.md) instead.

## Reading the file

`parseDFA()` reads line by line. Anything after `#` is ignored.

| Line | Meaning |
|---|---|
| `DFA 0 1` (first line) | the symbols, in column order |
| `-> q0 q0 q1` | start state q0. On 0 it goes to q0, on 1 to q1 |
| `* q3 q3 q4` | final state q3 |
| `-> * q0 q0 q1` | q0 is both start and final |

How many `->` rows there are decides the job:

| Start states | Job |
|---|---|
| 1 | minimize the DFA |
| 2 | test whether the two DFAs are equivalent |
| 0 or 3+ | error |

Each of these is an error, and the message gives the line number:
- the first line doesn't start with `DFA`
- a symbol is listed twice
- a state is listed twice
- a row has too few next states (a missing transition) or too many
- a next state has no row of its own

`main()` then prints the task and the input table, runs `TableFilling.run()`, and prints `showResult()`.

## Common questions

**How do I enter the DFA the teacher gives at the defense?**
Fill in [machines/Defense.txt](../machines/Defense.txt), then run `python main.py machines/Defense.txt`. Until the `___` blanks are replaced, it stops with an error about `___`.

**Do the columns have to line up?**
No. Any amount of spacing works. Lining them up only makes the file easier to read.

## It's working if

- A slide table typed in as written runs without an error.
- A table with a blank cell stops with "is missing a transition" and the line number.

## Where it fits

It is the first step: file → `main.py` → [State and DFA](state-and-dfa.md) → [TableFilling](table-filling.md) → printed answer. See the [README](../README.md) for the overview.
