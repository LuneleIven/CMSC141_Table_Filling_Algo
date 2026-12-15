# tests

## What it does

[tests/test_table_filling.py](../tests/test_table_filling.py) checks the program's answers against the course's own answers: the worked examples in the Lesson 2.2.3 slides and Lesson Exercises 9 and 10. It checks **every round**, not just the final answer. A right answer reached by the wrong steps still fails, because the instructor grades the process.

## When to reach for it

- **How it's used:** run from the project folder with `python3 -m unittest discover tests -v`. It uses only Python's built-in `unittest`, so there is nothing to install.
- **Reach for this when** you have changed `table_filling.py` or `main.py` and want to know the slides still come out the same.

## What is checked

| Test class | Source | Checks |
|---|---|---|
| `ContainsOneOneZeroTest` | slides 10–16 | basis, all 3 rounds, blocks, partial and renamed tables |
| `NoDefinedLanguageMinTest` | slides 17–21 | q3 removed, all 3 rounds (round 2 in slide order), blocks |
| `ContainsOneOneZeroV1V2Test` | slides 25–30 | not equivalent, only `q3`/`r3` merge; round timing per the stated rule |
| `ContainsOneOneZeroV1V3Test` | slide 31 | not equivalent (slide says "do it yourself", so worked by hand) |
| `NoDefinedLanguageEquivTest` | slides 32–36 | basis, one empty round, equivalent |
| `LessonExerciseNineTest` | Lesson 2.2 #9 | D removed, rounds, 5 blocks with `F` and not `{D, F}` |
| `LessonExerciseTenTest` | Lesson 2.2 #10 | equivalent, blocks `{A, C, D}` and `{B, E}` |
| `ParserTest` | none | bad tables are rejected, and an unreachable state is removed |
| `TypedInputTest` | none | a typed table gives the same rounds as the file, errors name the typed line, saving never overwrites |

Two helpers make the checks read like the slides. `solve()` loads a machine file and runs the algorithm quietly. `asDict()` turns a round into `{"q0,q3": ["q0,q2", "q1,q2"]}`, the same shape as the slide line `[q0, q3]: [q0, q2], [q1, q2]`.

## Common questions

**Why does one test expect 5 rounds when the slide shows 4?**
Slide 28 marks `[q2, r2]` one round early. The test follows the rule as the slides state it, and a comment above the test explains this. See [TableFilling](table-filling.md#common-questions).

## It's working if

- The run ends with `OK` and reports 29 tests.

## Where it fits

It is a check that sits beside the program. It drives [main.py](main.md)'s `parseDFA()` and [TableFilling](table-filling.md) directly, with no printing. See the [README](../README.md) for the overview.
