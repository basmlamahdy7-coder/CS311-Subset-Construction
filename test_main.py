
import sys
import os
import unittest

# Allow importing main.py from the project root
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from main import NFA, determinize, equivalent_dfas


class TestSubsetConstruction(unittest.TestCase):

    def setUp(self):
        # NFA accepting binary strings ending with 1
        self.nfa = NFA(
            states={"q0", "q1"},
            alphabet={"0", "1"},
            transitions={
                ("q0", "0"): {"q0"},
                ("q0", "1"): {"q0", "q1"},
                ("q1", "0"): set(),
                ("q1", "1"): set()
            },
            start_state="q0",
            final_states={"q1"}
        )

    def test_traditional_acceptance(self):
        dfa = determinize(self.nfa)

        self.assertTrue(dfa.accepts("1"))
        self.assertTrue(dfa.accepts("01"))
        self.assertTrue(dfa.accepts("101"))

        self.assertFalse(dfa.accepts(""))
        self.assertFalse(dfa.accepts("0"))
        self.assertFalse(dfa.accepts("10"))

    def test_reduced_acceptance(self):
        dfa = determinize(self.nfa, use_reduction=True)

        self.assertTrue(dfa.accepts("1"))
        self.assertTrue(dfa.accepts("01"))
        self.assertTrue(dfa.accepts("101"))

        self.assertFalse(dfa.accepts(""))
        self.assertFalse(dfa.accepts("0"))
        self.assertFalse(dfa.accepts("10"))

    def test_language_equivalence(self):
        traditional = determinize(self.nfa)
        reduced = determinize(self.nfa, use_reduction=True)

        self.assertTrue(
            equivalent_dfas(traditional, reduced)
        )

    def test_invalid_input_symbol(self):
        dfa = determinize(self.nfa)

        self.assertFalse(dfa.accepts("2"))


if __name__ == "__main__":
    unittest.main()
