"""Driver: read a DFA table from a file and run the table-filling algorithm.

Usage:
    python main.py machines/contains_110.txt

The file is the transition table as the slides write it:

    DFA    0   1
    -> q0  q0  q1
    q1     q0  q2
    * q3   q3  q4

The first line is 'DFA' followed by the input symbols. Each row is a state:
'->' marks a start state, '*' marks a final state, then the state's name,
then the next state for each symbol in the order of the first line.
One start state: minimize the DFA. Two start states: the file holds two DFAs
and the program tests if they are equivalent. '#' starts a comment.
"""

import sys

from table_filling import DFA, State, TableFilling


def parseDFA(path):
    """Read the file and return a DFA. Raise ValueError (with the line number)
    if the table is not a complete DFA."""
    with open(path, encoding="utf-8-sig") as dfaFile:
        lines = [(number, raw.partition("#")[0].split())
                 for number, raw in enumerate(dfaFile, start=1)]
    lines = [(number, words) for number, words in lines if words]
    if not lines:
        raise ValueError(f"{path}: The file is empty.")

    number, header = lines[0]
    if header[0] != "DFA" or len(header) < 2:
        raise ValueError(f"{path}:{number}: The first line must be 'DFA' followed by the symbols, e.g. 'DFA 0 1'.")
    alphabet = header[1:]
    if len(set(alphabet)) != len(alphabet):
        raise ValueError(f"{path}:{number}: A symbol is listed twice.")

    rows = []   # (line number, name, isStart, isFinal, next state names)
    for number, words in lines[1:]:
        isStart = isFinal = False
        # Markers come before the name: '->', '*', or both ('-> *', '->*').
        while words and words[0] in ("->", "*", "->*", "*->"):
            isStart = isStart or "->" in words[0]
            isFinal = isFinal or "*" in words[0]
            words = words[1:]
        if not words:
            raise ValueError(f"{path}:{number}: Missing the state name.")
        name, targets = words[0], words[1:]
        if len(targets) < len(alphabet):
            raise ValueError(f"{path}:{number}: {name} is missing a transition. "
                             f"Every state needs one next state for each symbol ({', '.join(alphabet)}).")
        if len(targets) > len(alphabet):
            raise ValueError(f"{path}:{number}: {name} has more next states than symbols.")
        if any(name == row[1] for row in rows):
            raise ValueError(f"{path}:{number}: State {name} is listed twice.")
        rows.append((number, name, isStart, isFinal, targets))

    names = {row[1] for row in rows}
    for number, name, _, _, targets in rows:
        for target in targets:
            if target not in names:
                raise ValueError(f"{path}:{number}: {name} goes to {target}, which has no row in the table.")

    starts = [row[1] for row in rows if row[2]]
    if len(starts) not in (1, 2):
        raise ValueError(f"{path}: Mark one start state with '->' to minimize, "
                         f"or two to test equivalence (found {len(starts)}).")

    states = {name: State(name, isFinal) for _, name, _, isFinal, _ in rows}
    for _, name, _, _, targets in rows:
        for symbol, target in zip(alphabet, targets):
            states[name].setNext(symbol, states[target])
    return DFA(list(states.values()), alphabet, starts)


def main():
    sys.stdout.reconfigure(encoding="utf-8")   # Windows console cannot print δ otherwise
    if len(sys.argv) != 2:
        print("Usage: python main.py <DFA file>", file=sys.stderr)
        return 2
    try:
        dfa = parseDFA(sys.argv[1])
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    task = "Minimize the DFA" if len(dfa.starts) == 1 else \
        "Determine if the two DFAs are equivalent"
    print(f"{task}:\n")
    dfa.showTable()

    tableFilling = TableFilling(dfa)
    tableFilling.run()
    tableFilling.showResult()
    return 0


if __name__ == "__main__":
    sys.exit(main())
