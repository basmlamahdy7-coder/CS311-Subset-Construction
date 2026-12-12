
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

    def test_actual_state_reduction(self):
        # Construct an NFA where one state strictly simulates another.
        # The reduction should remove the redundant state.

        reduction_nfa = NFA(
            states={"s", "p", "q"},
            alphabet={"a"},
            transitions={
                ("s", "a"): {"p", "q"},
                ("p", "a"): {"p"},
                ("q", "a"): set()
            },
            start_state="s",
            final_states={"p", "q"}
        )

        traditional = determinize(reduction_nfa)
        reduced = determinize(
            reduction_nfa,
            use_reduction=True
        )

        # Traditional construction should produce 3 states.
        self.assertEqual(len(traditional.states), 3)

        # Simulation-based reduction should produce 2 states.
        self.assertEqual(len(reduced.states), 2)

        # Both DFAs must accept exactly the same language.
        self.assertTrue(
            equivalent_dfas(traditional, reduced)
        )

        # Check representative accepted and rejected words.
        for word in ["a", "aa", "aaa"]:
            self.assertTrue(traditional.accepts(word))
            self.assertTrue(reduced.accepts(word))

        self.assertFalse(traditional.accepts(""))
        self.assertFalse(reduced.accepts(""))


if __name__ == "__main__":
    unittest.main()
