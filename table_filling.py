"""
    1. Remove the unreachable states. They are left out of the table.
    2. Table-filling algorithm on a lower-triangular table.
       Basis: every accepting / non-accepting pair is distinguishable.
       Recursion (one round at a time): for each pair marked in the previous
       round, find the unmarked pairs whose transitions on the same symbol
       land on that pair, and mark them:
           [q0, q3]: [q0, q2], [q1, q2]
           [q0, q4]: None
       Stop when a whole round marks nothing new.
    3. Non-distinguishable (unmarked) pairs are equivalent states.
       Minimization: equivalent states merge into one block. The start block
       holds the original start state; a block is final if it holds a final state.
       Equivalence of two DFAs: one table over both DFAs; the DFAs are
       equivalent if their start states are equivalent.

In the printed table, X is a pair marked in the latest step and x is a pair
marked in an earlier step (the slides use a black X and a grey X).
"""


class State:
    """A state and its row of the transition table."""

    def __init__(self, name, isFinal=False):
        self.name = name
        self.isFinal = isFinal
        self.next = {}   # {symbol: State}

    def setNext(self, symbol, state):
        """Set δ(self, symbol) = state."""
        self.next[symbol] = state

    def delta(self, symbol):
        """Return δ(self, symbol), the State reached on symbol."""
        return self.next[symbol]

    def __repr__(self):
        return f"State({self.name!r})"


class DFA:
    """A DFA written as a transition table. It may have more than one start
    state: two start states means two DFAs put in one table (equivalence)."""

    def __init__(self, states, alphabet, starts):
        """
        states:   list of State, in the order of the table rows
        alphabet: list of input symbols, in the order of the table columns
        starts:   list of names of the start states
        """
        self.states = list(states)
        self.alphabet = list(alphabet)
        self.starts = list(starts)

    def state(self, name):
        """Return the State with this name."""
        for state in self.states:
            if state.name == name:
                return state
        raise KeyError(name)

    def reachableStates(self):
        """Names of the states reachable from a start state, in table order."""
        reached = set(self.starts)
        toVisit = list(self.starts)
        while toVisit:
            state = self.state(toVisit.pop())
            for symbol in self.alphabet:
                nextName = state.delta(symbol).name
                if nextName not in reached:
                    reached.add(nextName)
                    toVisit.append(nextName)
        return [state.name for state in self.states if state.name in reached]

    def showTable(self, header="DFA"):
        """Print the transition table the way the slides write it, with
        'header' in the corner ('DFA', or 'M-DFA' for a minimized one):

            DFA    0   1
            -> q0  q0  q1
            * q3   q3  q4
        """
        def label(state):
            marks = ("->" if state.name in self.starts else "") + \
                    (" *" if state.isFinal else "")
            return f"{marks.strip()} {state.name}".strip()

        rows = [[header, *self.alphabet]]
        rows += [[label(s), *(s.delta(a).name for a in self.alphabet)] for s in self.states]
        widths = [max(len(row[col]) for row in rows) for col in range(len(rows[0]))]
        for row in rows:
            print("  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())


class TableFilling:
    """Runs the table-filling algorithm on a DFA, step by step."""

    def __init__(self, dfa):
        self.dfa = dfa
        self.order = [state.name for state in dfa.states]  # table order
        self.removed = []      # unreachable state names
        self.basisPairs = []   # pairs marked by the basis
        self.rounds = []       # one list per round of (pair, [pairs it marked])
        self.marked = {}       # {pair: step it was marked in; 0 is the basis}

    # ---------- pairs ----------

    def pair(self, p, q):
        """The pair {p, q} as a tuple in table order, e.g. ('q0', 'q3')."""
        return (p, q) if self.order.index(p) < self.order.index(q) else (q, p)

    def allPairs(self):
        """Every pair of the table, column by column (q0's column first)."""
        return [(p, q) for i, p in enumerate(self.order) for q in self.order[i + 1:]]

    @staticmethod
    def formatPair(pair):
        return f"[{pair[0]}, {pair[1]}]"

    # ---------- the steps ----------

    def removeUnreachable(self):
        """Step 1: drop the states no start state can reach. Return their names."""
        reachable = self.dfa.reachableStates()
        self.removed = [name for name in self.order if name not in reachable]
        self.order = reachable
        return self.removed

    def basis(self):
        """Basis: a pair of one accepting and one non-accepting state is
        distinguishable. Mark them all. Return the marked pairs."""
        final = {state.name: state.isFinal for state in self.dfa.states}
        self.basisPairs = [(p, q) for p, q in self.allPairs() if final[p] != final[q]]
        for pair in self.basisPairs:
            self.marked[pair] = 0
        return self.basisPairs

    def sourcePairs(self, destination):
        """Unmarked pairs {p, q} with {δ(p, a), δ(q, a)} = destination for
        some symbol a, in table order."""
        found = []
        for p, q in self.allPairs():
            if (p, q) in self.marked:
                continue
            for symbol in self.dfa.alphabet:
                nextP = self.dfa.state(p).delta(symbol).name
                nextQ = self.dfa.state(q).delta(symbol).name
                if nextP != nextQ and self.pair(nextP, nextQ) == destination:
                    found.append((p, q))
                    break
        return found

    def nextRound(self):
        """Recursion, one round: for each pair marked in the previous step,
        mark the unmarked pairs that lead to it. A pair found earlier in this
        round is already marked, so it is listed once, under the first pair
        that found it. Return this round's [(pair, [found pairs])]."""
        step = len(self.rounds) + 1
        previous = [pair for pair in self.allPairs() if self.marked.get(pair) == step - 1]
        thisRound = []
        for destination in previous:
            found = self.sourcePairs(destination)
            for pair in found:
                self.marked[pair] = step
            thisRound.append((destination, found))
        self.rounds.append(thisRound)
        return thisRound

    def run(self, show=True):
        """Run every step (remove unreachable, basis, rounds until nothing new).
        With show=True, print each step and the table after it."""
        removed = self.removeUnreachable()
        if show:
            print("\n1. Remove the unreachable states: ", end="")
            if not removed:
                print("All states are reachable from the start state.")
            else:
                verb = "is" if len(removed) == 1 else "are"
                print(f"{', '.join(removed)} {verb} unreachable from the start state. "
                      f"{'It is' if len(removed) == 1 else 'They are'} not included in the table.")
            print("\n2. Do the table-filling algorithm.")

        self.basis()
        if show:
            print("\nBasis: accepting and non-accepting states are distinguishable.")
            print("  " + (", ".join(map(self.formatPair, self.basisPairs)) or "None"))
            self.showTable()

        while True:
            thisRound = self.nextRound()
            if show:
                print(f"\nRound {len(self.rounds)}: If the destination pair is distinguishable, "
                      "the source pairs with the same transition are also distinguishable.")
                for destination, found in thisRound:
                    listed = ", ".join(map(self.formatPair, found)) or "None"
                    print(f"  {self.formatPair(destination)}: {listed}")
                if any(found for _, found in thisRound):
                    self.showTable()
                else:
                    print("  No new distinguishable pairs. The table is done.")
            if not any(found for _, found in thisRound):
                break
        return self

    # ---------- results ----------

    def equivalentPairs(self):
        """The pairs left unmarked: non-distinguishable, so equivalent."""
        return [pair for pair in self.allPairs() if pair not in self.marked]

    def equivalentBlocks(self):
        """Group the states into blocks of equivalent states, in table order:
        [['q0'], ['q1'], ['q2'], ['q3', 'q4', 'q5']]"""
        blocks = []
        for name in self.order:
            for block in blocks:
                if self.pair(block[0], name) not in self.marked:
                    block.append(name)
                    break
            else:
                blocks.append([name])
        return blocks

    @staticmethod
    def blockName(block):
        """'q2' for a single state, '[q3,q4,q5]' for merged states."""
        return block[0] if len(block) == 1 else "[" + ",".join(block) + "]"

    @staticmethod
    def newNames(blocks):
        """Number the blocks in row order, keeping the letter the states use:
        q0, q1, q2, [q3,q4,q5] -> q0, q1, q2, q3 and A, [B,H], C, F -> A, B, C, D."""
        first = blocks[0][0]
        prefix = first.rstrip("0123456789")
        if prefix != first:                       # names like q0, r12: prefix + number
            return [f"{prefix}{number}" for number in range(len(blocks))]
        return [chr(ord(first[0]) + number) for number in range(len(blocks))]   # names like A, B

    def minimize(self, renamed=False):
        """Build the minimized DFA from the blocks.
        renamed=False: the partial DFA, merged states keep their block name '[q3,q4,q5]'.
        renamed=True:  the blocks are renumbered in row order (see newNames)."""
        blocks = self.equivalentBlocks()
        blockOf = {name: block for block in blocks for name in block}
        newName = dict(zip(map(tuple, blocks), self.newNames(blocks)))

        def nameOf(block):
            return newName[tuple(block)] if renamed else self.blockName(block)

        states = {}
        for block in blocks:
            isFinal = any(self.dfa.state(name).isFinal for name in block)
            states[nameOf(block)] = State(nameOf(block), isFinal)
        for block in blocks:
            source = self.dfa.state(block[0])   # any state of the block works: they all agree
            for symbol in self.dfa.alphabet:
                target = blockOf[source.delta(symbol).name]
                states[nameOf(block)].setNext(symbol, states[nameOf(target)])
        starts = [nameOf(blockOf[start]) for start in self.dfa.starts]
        return DFA(list(states.values()), self.dfa.alphabet, starts)

    def areEquivalent(self):
        """Two DFAs in one table are equivalent if their start states are."""
        first, second = self.dfa.starts
        return self.pair(first, second) not in self.marked

    def showResult(self):
        """Print the equivalent states, then the minimized DFA or the verdict."""
        pairs = self.equivalentPairs()
        print("\n3. Non-distinguishable pairs are equivalent states.")
        print("  " + (", ".join(map(self.formatPair, pairs)) or "None"))
        merged = [block for block in self.equivalentBlocks() if len(block) > 1]
        for block in merged:
            print(f"  Therefore {self.listNames(block)} are equivalent.")
        if not merged:
            print("  Therefore no two states are equivalent.")

        if len(self.dfa.starts) == 1:
            print("\nPartial DFA (combine equivalent states):")
            self.minimize().showTable('"M-DFA"')
            print("\nRenamed states:")
            self.minimize(renamed=True).showTable("M-DFA")
        else:
            first, second = self.dfa.starts
            if self.areEquivalent():
                print(f"\nTherefore the DFAs are equivalent because the start states "
                      f"({first} and {second}) are equivalent.")
            else:
                print(f"\nTherefore the DFAs are not equivalent because the start states "
                      f"({first} and {second}) are not equivalent.")

    @staticmethod
    def listNames(names):
        """'q3 and q4' or 'q3, q4, and q5'."""
        if len(names) == 2:
            return f"{names[0]} and {names[1]}"
        return ", ".join(names[:-1]) + f", and {names[-1]}"

    def showTable(self):
        """Print the lower-triangular table. X: marked in the latest step,
        x: marked in an earlier step, blank: not marked (yet).

                q0  q1  q2
            q1  X
            q2  x   X
            q3  x   x
        """
        latest = max(self.marked.values(), default=0)
        width = max(len(name) for name in self.order)
        header = " " * width + "".join(f"  {name:<{width}}" for name in self.order[:-1])
        print("\n" + header.rstrip())
        for row, rowName in enumerate(self.order[1:], start=1):
            cells = []
            for colName in self.order[:row]:
                step = self.marked.get(self.pair(colName, rowName))
                mark = "" if step is None else ("X" if step == latest else "x")
                cells.append(f"  {mark:<{width}}")
            print(f"{rowName:<{width}}" + "".join(cells).rstrip())
