
from collections import deque


class NFA:
    """Represents a Nondeterministic Finite Automaton."""

    def __init__(self, states, alphabet, transitions, start_state, final_states):
        self.states = set(states)
        self.alphabet = set(alphabet)
        self.transitions = transitions
        self.start_state = start_state
        self.final_states = set(final_states)

    def move(self, current_states, symbol):
        """Return all states reachable using the given symbol."""
        result = set()

        for state in current_states:
            result.update(self.transitions.get((state, symbol), set()))

        return frozenset(result)


class DFA:
    """Represents a Deterministic Finite Automaton."""

    def __init__(self, states, alphabet, transitions, start_state, final_states):
        self.states = set(states)
        self.alphabet = set(alphabet)
        self.transitions = transitions
        self.start_state = start_state
        self.final_states = set(final_states)

    def accepts(self, word):
        """Check whether the DFA accepts the input word."""
        current = self.start_state

        for symbol in word:
            if symbol not in self.alphabet:
                return False

            current = self.transitions[(current, symbol)]

        return current in self.final_states


def compute_simulation(nfa):
    """
    Compute a forward simulation relation.

    relation[p][q] is True if p simulates q:
    every transition from q can be matched by a transition from p,
    and p is accepting whenever q is accepting.
    """

    relation = {}

    for p in nfa.states:
        for q in nfa.states:
            relation[(p, q)] = (
                q not in nfa.final_states or p in nfa.final_states
            )

    changed = True

    while changed:
        changed = False

        for p in nfa.states:
            for q in nfa.states:
                if not relation[(p, q)]:
                    continue

                for symbol in nfa.alphabet:
                    p_targets = nfa.transitions.get((p, symbol), set())
                    q_targets = nfa.transitions.get((q, symbol), set())

                    for q_next in q_targets:
                        matched = any(
                            relation[(p_next, q_next)]
                            for p_next in p_targets
                        )

                        if not matched:
                            relation[(p, q)] = False
                            changed = True
                            break

                    if not relation[(p, q)]:
                        break

    return relation


def reduce_subset(subset, relation):
    """
    Remove a state q when another state p in the same subset
    strictly simulates q.

    Mutually simulating states are kept together to avoid
    removing both states.
    """

    subset = set(subset)
    redundant = set()

    for q in subset:
        for p in subset:
            if p == q:
                continue

            p_simulates_q = relation[(p, q)]
            q_simulates_p = relation[(q, p)]

            if p_simulates_q and not q_simulates_p:
                redundant.add(q)
                break

    return frozenset(subset - redundant)


def determinize(nfa, use_reduction=False):
    """
    Convert an NFA into a DFA using subset construction.

    The optional reduction is an educational simulation-based
    pruning experiment, not a complete implementation of the paper.
    """

    relation = compute_simulation(nfa) if use_reduction else None

    def normalize(subset):
        if use_reduction:
            return reduce_subset(subset, relation)
        return frozenset(subset)

    start = normalize({nfa.start_state})

    discovered = {start}
    queue = deque([start])
    transitions = {}

    while queue:
        current = queue.popleft()

        for symbol in sorted(nfa.alphabet):
            next_subset = normalize(nfa.move(current, symbol))

            transitions[(current, symbol)] = next_subset

            if next_subset not in discovered:
                discovered.add(next_subset)
                queue.append(next_subset)

    final_states = {
        state
        for state in discovered
        if state.intersection(nfa.final_states)
    }

    return DFA(
        states=discovered,
        alphabet=nfa.alphabet,
        transitions=transitions,
        start_state=start,
        final_states=final_states
    )


def equivalent_dfas(dfa1, dfa2):
    """Check whether two complete DFAs accept the same language."""

    if dfa1.alphabet != dfa2.alphabet:
        return False

    start_pair = (dfa1.start_state, dfa2.start_state)
    visited = {start_pair}
    queue = deque([start_pair])

    while queue:
        state1, state2 = queue.popleft()

        if (
            (state1 in dfa1.final_states)
            != (state2 in dfa2.final_states)
        ):
            return False

        for symbol in dfa1.alphabet:
            next_pair = (
                dfa1.transitions[(state1, symbol)],
                dfa2.transitions[(state2, symbol)]
            )

            if next_pair not in visited:
                visited.add(next_pair)
                queue.append(next_pair)

    return True


def format_state(state):
    """Format a DFA subset for display."""
    if not state:
        return "{}"

    return "{" + ", ".join(sorted(state)) + "}"


def display_dfa(dfa, title):
    """Display the DFA states and transitions."""

    print("\n" + title)
    print("=" * len(title))
    print("Number of states:", len(dfa.states))
    print("Start state:", format_state(dfa.start_state))

    final_names = sorted(format_state(s) for s in dfa.final_states)
    print("Final states:", final_names)

    print("Transitions:")

    for (source, symbol), destination in sorted(
        dfa.transitions.items(),
        key=lambda item: (format_state(item[0][0]), item[0][1])
    ):
        print(
            format_state(source),
            "--" + symbol + "-->",
            format_state(destination)
        )


def main():
    # Example NFA:
    # It accepts binary strings ending with 1.

    nfa = NFA(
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

    traditional = determinize(nfa)
    reduced = determinize(nfa, use_reduction=True)

    display_dfa(traditional, "Traditional Subset Construction")
    display_dfa(reduced, "Simulation-Based Reduction")

    print("\nLanguage equivalence:")
    print(equivalent_dfas(traditional, reduced))

    test_words = ["", "0", "1", "01", "10", "101", "110", "111"]

    print("\nSample tests:")
    for word in test_words:
        print(
            repr(word),
            "| Traditional:", traditional.accepts(word),
            "| Reduced:", reduced.accepts(word)
        )


if __name__ == "__main__":
    main()
