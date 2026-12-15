"""Driver: read a DFA table and run the table-filling algorithm.

Usage:
    python3 main.py machines/contains_110.txt   (read the DFA from a file)
    python3 main.py                             (type the DFA in the terminal)

The DFA is the transition table as the slides write it:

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

import os
import sys

from table_filling import DFA, State, TableFilling

MACHINES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "machines")


def parseDFA(path):
    """Read the file and return a DFA. Raise ValueError (with the line number)
    if the table is not a complete DFA."""
    with open(path, encoding="utf-8-sig") as dfaFile:
        return parseLines(dfaFile.readlines(), path)


def parseLines(text, path):
    """Turn the lines of a DFA table into a DFA. 'path' names where the lines
    came from, so an error can say 'file.txt:3:' or 'typed input:3:'."""
    lines = [(number, raw.partition("#")[0].split())
             for number, raw in enumerate(text, start=1)]
    lines = [(number, words) for number, words in lines if words]
    if not lines:
        raise ValueError(f"{path}: The DFA is empty.")

    number, header = lines[0]
    if header[0] != "DFA" or len(header) < 2:
        raise ValueError(f"{path}:{number}: The first line must be 'DFA' followed by the symbols, e.g. 'DFA 0 1'.")
    alphabet = header[1:]
    if len(set(alphabet)) != len(alphabet):
        raise ValueError(f"{path}:{number}: A symbol is listed twice.")

    rows = []   # (line number, name, isStart, isFinal, next state names)
    for number, words in lines[1:]:
        isStart = isFinal = False
        # Markers come before the name: '->', '*', or both, with or without
        # spaces ('-> * q0', '->*q0', '*q1'). Peel them off one at a time.
        while words and words[0].startswith(("->", "*")):
            marker = "->" if words[0].startswith("->") else "*"
            isStart = isStart or marker == "->"
            isFinal = isFinal or marker == "*"
            words[0] = words[0][len(marker):]
            if not words[0]:
                words = words[1:]
        if not words:
            raise ValueError(f"{path}:{number}: Missing the state name.")
        name, targets = words[0], words[1:]
        if len(targets) < len(alphabet):
            raise ValueError(f"{path}:{number}: {name} is missing a transition. "
                             f"Every state needs one next state for each symbol ({', '.join(alphabet)}).")
        if len(targets) > len(alphabet):
            raise ValueError(f"{path}:{number}: {name} has more next states than symbols.")
        if any(target.startswith(("->", "*")) for target in targets):
            raise ValueError(f"{path}:{number}: '->' and '*' go before the state name at the "
                             f"start of the row, not on a next state.")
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


def typeDFA():
    """Let the user type the DFA table in the terminal, one row per line,
    and stop at the first empty line. Return the typed lines."""
    print("Type the DFA table, one row per line, the same way as a machine file:")
    print("    DFA 0 1")
    print("    -> q0 q0 q1")
    print("    * q1 q0 q1")
    print("Press Enter on an empty line when you are done.\n")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:        # the input ended without an empty line
            break
        if not line.strip():
            if lines:
                break
            continue            # skip empty lines before the table starts
        lines.append(line + "\n")
    return lines


def saveDFA(lines, folder=MACHINES):
    """Offer to save the typed table as a new file in machines/.
    Never overwrite a file that already exists."""
    while True:
        try:
            name = input("Save it as a new file in machines/? Type a file name, "
                         "or press Enter to skip: ").strip()
        except EOFError:
            name = ""
        if not name:
            print()
            return
        if os.path.basename(name) != name:
            print("Type just a file name, without folders.")
            continue
        if not name.endswith(".txt"):
            name += ".txt"
        path = os.path.join(folder, name)
        if os.path.exists(path):
            print(f"machines/{name} already exists. Choose another name.")
            continue
        with open(path, "w", encoding="utf-8") as dfaFile:
            dfaFile.writelines(lines)
        print(f"Saved as machines/{name}. Next time run: python3 main.py machines/{name}\n")
        return


def main():
    sys.stdout.reconfigure(encoding="utf-8")   # so state names with any character print on Windows too
    if len(sys.argv) > 2:
        print("Usage: python3 main.py [DFA file]", file=sys.stderr)
        return 2
    try:
        if len(sys.argv) == 2:
            dfa = parseDFA(sys.argv[1])
        else:
            lines = typeDFA()
            dfa = parseLines(lines, "typed input")
            saveDFA(lines)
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
