# State and DFA

## What it does

`State` and `DFA` ([table_filling.py](../table_filling.py)) hold the transition table, as on the slides. A `State` is one row: its name, whether it is final (`*`), and where it goes on each symbol. A `DFA` is the whole table: its rows in order, the alphabet (the column headers), and the start states (`->`).

A `DFA` may have **two start states**. That is how two DFAs share one table to test equivalence (slides 25 and 32), so there is no separate "pair of DFAs" class.

## When to reach for it

- **How it's used:** [main.py](main.md) builds them from the file. [TableFilling](table-filling.md) reads them, and `minimize()` builds a new `DFA` for the answer.
- **Reach for this when** you need a state's transition or the table as a whole. For the algorithm itself, use [TableFilling](table-filling.md).

## The pieces

| Name | Plain meaning |
|---|---|
| `State.next` | the state's row: `{symbol: next State}` |
| `State.setNext(a, s)` | write δ(state, a) = s into the row |
| `State.delta(a)` | read δ(state, a) |
| `DFA.state(name)` | find a row by its name |
| `DFA.reachableStates()` | start at every start state, follow arrows until nothing new turns up, and return what was reached in table order |
| `DFA.showTable()` | print the table with `->` and `*`, like the slides |

**δ** is the word to keep in mind: everything here exists to answer "where does this state go on this symbol?"

## Common questions

**Why does `reachableStates()` start from every start state?**
In equivalence mode, each DFA's states are reached from that DFA's own start state. Starting from only one would wrongly remove the other DFA's states.

## Where it fits

It is the data the whole program shares: [main.py](main.md) fills it in, and [TableFilling](table-filling.md) reads it. See the [README](../README.md) for the overview.
