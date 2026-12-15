"""Tests: the program's step-by-step answers must match the course's answers
(Lesson 2.2.3 slides and Lesson 2.2 exercises).

Run from the repo root:
    python -m unittest discover tests -v
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

import main
from main import parseDFA, parseLines, saveDFA, typeDFA
from table_filling import TableFilling

MACHINES = os.path.join(os.path.dirname(__file__), "..", "machines")


def solve(fileName):
    """Read a machine file, run the table-filling algorithm, return the result."""
    tableFilling = TableFilling(parseDFA(os.path.join(MACHINES, fileName)))
    tableFilling.run(show=False)
    return tableFilling


def asDict(oneRound):
    """Turn a round into {"q0,q3": ["q0,q2", "q1,q2"], ...} so it is easy to read."""
    return {",".join(pair): [",".join(found) for found in foundPairs]
            for pair, foundPairs in oneRound}


def transitions(dfa):
    """The table of a DFA as {state name: (isFinal, {symbol: next state name})}."""
    return {state.name: (state.isFinal,
                         {symbol: state.delta(symbol).name for symbol in dfa.alphabet})
            for state in dfa.states}


class ContainsOneOneZeroTest(unittest.TestCase):
    """contains_110.txt (slides 10-16): minimization."""

    def setUp(self):
        self.tf = solve("contains_110.txt")

    def testRemoved(self):
        self.assertEqual(self.tf.removed, [])

    def testBasis(self):
        self.assertEqual(self.tf.basisPairs, [
            ("q0", "q3"), ("q0", "q4"), ("q0", "q5"),
            ("q1", "q3"), ("q1", "q4"), ("q1", "q5"),
            ("q2", "q3"), ("q2", "q4"), ("q2", "q5")])

    def testRounds(self):
        self.assertEqual(len(self.tf.rounds), 3)
        self.assertEqual(asDict(self.tf.rounds[0]), {
            "q0,q3": ["q0,q2", "q1,q2"], "q0,q4": [], "q0,q5": [],
            "q1,q3": [], "q1,q4": [], "q1,q5": [],
            "q2,q3": [], "q2,q4": [], "q2,q5": []})
        self.assertEqual(asDict(self.tf.rounds[1]), {"q0,q2": [], "q1,q2": ["q0,q1"]})
        self.assertEqual(asDict(self.tf.rounds[2]), {"q0,q1": []})

    def testBlocks(self):
        self.assertEqual(self.tf.equivalentBlocks(),
                         [["q0"], ["q1"], ["q2"], ["q3", "q4", "q5"]])

    def testMinimizedDFA(self):
        minimized = self.tf.minimize()
        merged = "[q3,q4,q5]"
        self.assertEqual(minimized.starts, ["q0"])
        self.assertEqual(transitions(minimized), {
            "q0": (False, {"0": "q0", "1": "q1"}),
            "q1": (False, {"0": "q0", "1": "q2"}),
            "q2": (False, {"0": merged, "1": "q2"}),
            merged: (True, {"0": merged, "1": merged})})

    def testRenamedDFA(self):
        # The "Renamed states" table: [q3,q4,q5] becomes q3.
        renamed = self.tf.minimize(renamed=True)
        self.assertEqual(renamed.starts, ["q0"])
        self.assertEqual(transitions(renamed), {
            "q0": (False, {"0": "q0", "1": "q1"}),
            "q1": (False, {"0": "q0", "1": "q2"}),
            "q2": (False, {"0": "q3", "1": "q2"}),
            "q3": (True, {"0": "q3", "1": "q3"})})


class NoDefinedLanguageMinTest(unittest.TestCase):
    """no_defined_language_min.txt (slides 17-21): minimization, q3 unreachable."""

    def setUp(self):
        self.tf = solve("no_defined_language_min.txt")

    def testRemoved(self):
        self.assertEqual(self.tf.removed, ["q3"])

    def testBasis(self):
        self.assertEqual(self.tf.basisPairs, [
            ("q0", "q2"), ("q1", "q2"), ("q2", "q4"),
            ("q2", "q5"), ("q2", "q6"), ("q2", "q7")])

    def testRounds(self):
        self.assertEqual(len(self.tf.rounds), 3)
        self.assertEqual(asDict(self.tf.rounds[0]), {
            "q0,q2": [],
            "q1,q2": ["q0,q5"],
            "q2,q4": ["q1,q6", "q6,q7"],
            "q2,q5": ["q0,q1", "q0,q7", "q1,q4", "q4,q7"],
            "q2,q6": ["q1,q5", "q5,q6", "q5,q7"],
            "q2,q7": ["q4,q5"]})
        roundTwo = asDict(self.tf.rounds[1])
        self.assertEqual(roundTwo, {
            "q0,q1": [], "q0,q5": [], "q0,q7": [], "q1,q4": [], "q1,q5": [],
            "q1,q6": ["q0,q6"], "q4,q5": ["q4,q6"], "q4,q7": [],
            "q5,q6": [], "q5,q7": [], "q6,q7": []})
        # The slides list the round 2 pairs in this order.
        self.assertEqual(list(roundTwo), [
            "q0,q1", "q0,q5", "q0,q7", "q1,q4", "q1,q5", "q1,q6",
            "q4,q5", "q4,q7", "q5,q6", "q5,q7", "q6,q7"])
        self.assertEqual(asDict(self.tf.rounds[2]), {"q0,q6": [], "q4,q6": []})

    def testBlocks(self):
        self.assertEqual(self.tf.equivalentBlocks(),
                         [["q0", "q4"], ["q1", "q7"], ["q2"], ["q5"], ["q6"]])

    def testMinimizedDFA(self):
        minimized = self.tf.minimize()
        self.assertEqual(minimized.starts, ["[q0,q4]"])
        finals = [state.name for state in minimized.states if state.isFinal]
        self.assertEqual(finals, ["q2"])
        renamed = self.tf.minimize(renamed=True)
        # Renumbered in row order: [q0,q4] q0, [q1,q7] q1, q2, q5 -> q3, q6 -> q4.
        self.assertEqual(renamed.starts, ["q0"])
        self.assertEqual(transitions(renamed), {
            "q0": (False, {"0": "q1", "1": "q3"}),
            "q1": (False, {"0": "q4", "1": "q2"}),
            "q2": (True, {"0": "q0", "1": "q2"}),
            "q3": (False, {"0": "q2", "1": "q4"}),
            "q4": (False, {"0": "q4", "1": "q0"})})


class ContainsOneOneZeroV1V2Test(unittest.TestCase):
    """contains_110_v1_v2.txt (slides 25-30): the DFAs are NOT equivalent."""

    def setUp(self):
        self.tf = solve("contains_110_v1_v2.txt")

    def testNotEquivalent(self):
        self.assertFalse(self.tf.areEquivalent())
        merged = [block for block in self.tf.equivalentBlocks() if len(block) > 1]
        self.assertEqual(merged, [["q3", "r3"]])

    def testBasisAndRoundOne(self):
        self.assertEqual(len(self.tf.basisPairs), 12)
        roundOne = asDict(self.tf.rounds[0])
        self.assertEqual(roundOne["q0,q3"], ["q0,q2", "q1,q2"])
        self.assertEqual(roundOne["q3,r0"], ["q2,r0", "q2,r1"])
        self.assertEqual(roundOne["q0,r3"], ["q0,r2", "q1,r2"])
        self.assertEqual(roundOne["r0,r3"], ["r0,r2", "r1,r2"])

    # Slide 28 marks [q2, r2] one round early (it is found from [q2, r1], which
    # is itself only found in round 1). Following the stated rule, [q2, r2] is
    # found in round 2 and [q0, r0] in round 4 instead of 3. The final answer
    # is the same.
    def testLaterRounds(self):
        self.assertEqual(len(self.tf.rounds), 5)
        self.assertEqual(asDict(self.tf.rounds[1])["q2,r1"], ["q1,r0", "q2,r2"])
        self.assertEqual(asDict(self.tf.rounds[2])["q2,r2"], ["q1,r1"])
        self.assertEqual(self.tf.rounds[3], [(("q1", "r1"), [("q0", "r0")])])


class ContainsOneOneZeroV1V3Test(unittest.TestCase):
    """contains_110_v1_v3.txt (slide 31, "do it yourself"): NOT equivalent."""

    def testNotEquivalent(self):
        tf = solve("contains_110_v1_v3.txt")
        self.assertFalse(tf.areEquivalent())
        merged = [block for block in tf.equivalentBlocks() if len(block) > 1]
        self.assertEqual(merged, [["q3", "r3"]])


class NoDefinedLanguageEquivTest(unittest.TestCase):
    """no_defined_language_equiv.txt (slides 32-36): the DFAs are equivalent."""

    def setUp(self):
        self.tf = solve("no_defined_language_equiv.txt")

    def testBasis(self):
        self.assertEqual(self.tf.basisPairs, [
            ("q0", "q1"), ("q0", "r2"), ("q1", "r0"),
            ("q1", "r1"), ("r0", "r2"), ("r1", "r2")])

    def testOneRoundFindsNothing(self):
        self.assertEqual(len(self.tf.rounds), 1)
        self.assertEqual(asDict(self.tf.rounds[0]), {
            "q0,q1": [], "q0,r2": [], "q1,r0": [],
            "q1,r1": [], "r0,r2": [], "r1,r2": []})

    def testEquivalent(self):
        self.assertEqual(self.tf.equivalentBlocks(), [["q0", "r0", "r1"], ["q1", "r2"]])
        self.assertTrue(self.tf.areEquivalent())


class LessonExerciseNineTest(unittest.TestCase):
    """lesson_exercise_9.txt (HMU Fig 4.8): minimization, D is unreachable."""

    def setUp(self):
        self.tf = solve("lesson_exercise_9.txt")

    def testRemoved(self):
        self.assertEqual(self.tf.removed, ["D"])

    def testBasis(self):
        self.assertEqual(self.tf.basisPairs, [
            ("A", "C"), ("B", "C"), ("C", "E"), ("C", "F"), ("C", "G"), ("C", "H")])

    def testRounds(self):
        self.assertEqual(len(self.tf.rounds), 3)
        self.assertEqual(asDict(self.tf.rounds[0]), {
            "A,C": [],
            "B,C": ["A,F"],
            "C,E": ["B,G", "G,H"],
            "C,F": ["A,B", "A,H", "B,E", "E,H"],
            "C,G": ["B,F", "F,G", "F,H"],
            "C,H": ["E,F"]})
        # Round 2: only [B, G] and [E, F] find anything.
        foundInRoundTwo = {pair: found for pair, found in asDict(self.tf.rounds[1]).items() if found}
        self.assertEqual(foundInRoundTwo, {"B,G": ["A,G"], "E,F": ["E,G"]})
        # Round 3 finds nothing.
        self.assertFalse(any(found for _, found in self.tf.rounds[2]))

    def testBlocks(self):
        # {F}, not {D, F} as in the textbook, because D was removed.
        self.assertEqual(self.tf.equivalentBlocks(),
                         [["A", "E"], ["B", "H"], ["C"], ["F"], ["G"]])
        self.assertEqual(len(self.tf.minimize().states), 5)

    def testRenamedUsesLetters(self):
        # [A,E] A, [B,H] B, C, F -> D, G -> E.
        renamed = self.tf.minimize(renamed=True)
        self.assertEqual([state.name for state in renamed.states], ["A", "B", "C", "D", "E"])
        self.assertEqual(renamed.state("D").delta("1").name, "E")


class LessonExerciseTenTest(unittest.TestCase):
    """lesson_exercise_10.txt: the DFAs are equivalent."""

    def testEquivalent(self):
        tf = solve("lesson_exercise_10.txt")
        self.assertTrue(tf.areEquivalent())
        self.assertEqual(tf.equivalentBlocks(), [["A", "C", "D"], ["B", "E"]])
        self.assertEqual(len(tf.rounds), 1)
        self.assertFalse(any(found for _, found in tf.rounds[0]))


class ParserTest(unittest.TestCase):
    """parseDFA must reject tables that are not a complete DFA."""

    def parseText(self, text):
        """Write text to a temporary file and parse it."""
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "dfa.txt")
            with open(path, "w", encoding="utf-8") as dfaFile:
                dfaFile.write(text)
            return parseDFA(path)

    def testMissingTransition(self):
        with self.assertRaises(ValueError):
            self.parseText("DFA 0 1\n-> q0 q0 q1\n* q1 q0\n")

    def testNextStateWithoutRow(self):
        with self.assertRaises(ValueError):
            self.parseText("DFA 0 1\n-> q0 q0 q1\n* q1 q0 q9\n")

    def testNoStartState(self):
        with self.assertRaises(ValueError):
            self.parseText("DFA 0 1\nq0 q0 q1\n* q1 q0 q1\n")

    def testThreeStartStates(self):
        with self.assertRaises(ValueError):
            self.parseText("DFA 0 1\n-> q0 q0 q0\n-> q1 q1 q1\n-> * q2 q2 q2\n")

    def testStateListedTwice(self):
        with self.assertRaises(ValueError):
            self.parseText("DFA 0 1\n-> q0 q0 q1\n* q1 q0 q1\n* q1 q1 q1\n")

    def testFirstLineNotDFA(self):
        with self.assertRaises(ValueError):
            self.parseText("NFA 0 1\n-> q0 q0 q1\n* q1 q0 q1\n")

    def testMarkersGluedToName(self):
        # '->A' and '*C' with no space must still mark A as start and C as final.
        dfa = self.parseText("DFA 0 1\n->A B C\nB A D\n*C E F\n*D E F\n*E E F\nF F F\n")
        self.assertEqual(dfa.starts, ["A"])
        self.assertEqual([s.name for s in dfa.states if s.isFinal], ["C", "D", "E"])
        spaced = self.parseText("DFA 0 1\n-> * q0 q0 q1\nq1 q0 q1\n")
        glued = self.parseText("DFA 0 1\n->*q0 q0 q1\nq1 q0 q1\n")
        for dfa in (spaced, glued):
            self.assertEqual(dfa.starts, ["q0"])
            self.assertTrue(dfa.state("q0").isFinal)

    def testMarkerOnNextState(self):
        with self.assertRaisesRegex(ValueError, ":2: '->' and '\\*' go before"):
            self.parseText("DFA 0 1\n-> q0 q0 *q1\n* q1 q0 q1\n")

    def testUnreachableStateIsRemoved(self):
        # q2 goes to q1, but nothing goes to q2, so the start cannot reach it.
        tf = TableFilling(self.parseText("DFA 0 1\n-> q0 q0 q1\n* q1 q1 q1\nq2 q1 q1\n"))
        tf.run(show=False)
        self.assertEqual(tf.removed, ["q2"])
        self.assertEqual(tf.equivalentBlocks(), [["q0"], ["q1"]])


class TypedInputTest(unittest.TestCase):
    """Typing the DFA in the terminal must give the same answer as a file."""

    TABLE = ["DFA 0 1", "-> q0 q0 q1", "q1 q0 q2", "q2 q3 q2", "* q3 q4 q5",
             "* q4 q4 q5", "* q5 q4 q5"]

    def typed(self, answers):
        """Run typeDFA() with 'answers' as what the user types."""
        with mock.patch("builtins.input", side_effect=answers), \
                contextlib.redirect_stdout(io.StringIO()):
            return typeDFA()

    def testTypedMatchesFile(self):
        lines = self.typed(["", *self.TABLE, "", "ignored"])
        typedFill = TableFilling(parseLines(lines, "typed input"))
        typedFill.run(show=False)
        fileFill = solve("contains_110.txt")
        self.assertEqual(typedFill.equivalentBlocks(), fileFill.equivalentBlocks())
        self.assertEqual(typedFill.rounds, fileFill.rounds)

    def testEndOfInputStopsTyping(self):
        self.assertEqual(len(self.typed([*self.TABLE, EOFError])), len(self.TABLE))

    def testErrorNamesTypedLine(self):
        lines = self.typed(["DFA 0 1", "-> q0 q0 q1", "* q1 q0", ""])
        with self.assertRaisesRegex(ValueError, "typed input:3:"):
            parseLines(lines, "typed input")

    def testSaveMakesNewFileAndNeverOverwrites(self):
        lines = self.typed([*self.TABLE, ""])
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, "old.txt"), "w") as oldFile:
                oldFile.write("keep me")
            with mock.patch("builtins.input", side_effect=["old", "../up", "mine"]), \
                    contextlib.redirect_stdout(io.StringIO()):
                saveDFA(lines, folder)
            with open(os.path.join(folder, "old.txt")) as oldFile:
                self.assertEqual(oldFile.read(), "keep me")
            self.assertFalse(os.path.exists(os.path.join(folder, "..", "up.txt")))
            saved = TableFilling(parseDFA(os.path.join(folder, "mine.txt")))
            saved.run(show=False)
            self.assertEqual(saved.equivalentBlocks(), solve("contains_110.txt").equivalentBlocks())

    def testMainWithoutFileReadsTerminal(self):
        output = io.TextIOWrapper(io.BytesIO())   # main() calls stdout.reconfigure()
        with mock.patch.object(sys, "argv", ["main.py"]), \
                mock.patch("builtins.input", side_effect=[*self.TABLE, "", ""]), \
                contextlib.redirect_stdout(output):
            self.assertEqual(main.main(), 0)
        output.seek(0)
        printed = output.read()
        self.assertIn("Minimize the DFA:", printed)
        self.assertIn("Partial DFA (combine equivalent states):", printed)
        self.assertIn("* [q3,q4,q5]", printed)
        self.assertIn("Renamed states:", printed)


if __name__ == "__main__":
    unittest.main()
