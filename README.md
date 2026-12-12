# CS311 - Subset Construction Project

## Research Paper

**Title:** Deconstructing Subset Construction: Reducing While Determinizing

**Authors:** John Nicol and Markus Frohme

**Publication:** TACAS 2026, Lecture Notes in Computer Science, Volume 16506, pages 394–415.

**DOI:** https://doi.org/10.1007/978-3-032-22749-2_20

## Project Overview

This project demonstrates NFA-to-DFA conversion using Traditional Subset Construction and an educational Simulation-Based Reduction approach.

The purpose is to demonstrate how simulation relations can be used to explore possible reductions during determinization.

This is a simplified educational prototype inspired by the research paper. It is not a complete reproduction of the original research implementation.

## Project Structure

- `main.py`: Main implementation and program execution.
- `sample_input_output.txt`: Example input and expected output.
- `test_cases/test_main.py`: Automated test cases.
- `README.md`: Project documentation.
- `requirements.txt`: Project dependencies.

## Requirements

- Python 3.8 or later.
- No external packages are required.

## How to Run

Open a terminal in the project directory and run:

```bash
py main.py
```

To run the tests:

```bash
py -m unittest discover -s test_cases -v
```

## Example

The example NFA recognizes binary strings ending with `1`.

**Accepted examples:**
- `1`
- `01`
- `101`
- `111`

**Rejected examples:**
- Empty string
- `0`
- `10`
- `110`

## Testing

The test suite checks:

1. Traditional DFA acceptance.
2. Reduced DFA acceptance.
3. Language equivalence between both approaches.
4. Rejection of invalid input symbols.

**Test execution result:**
- Total tests: 4
- Passed: 4
- Failed: 0

## Simplifications and Limitations

- A basic forward simulation relation is computed.
- Simulation-based pruning is demonstrated during subset exploration.
- The current example produces two DFA states in both approaches; no states are removed in this particular example.
- The implementation does not reproduce all optimization techniques, registries, or experimental mechanisms in the original paper.
- The project is intended for educational demonstration.

## Course Topics

- Lecture 02: Deterministic Finite Automata.
- Lecture 03: Nondeterministic Finite Automata.
- Lecture 04: Regular Languages and Regular Expressions.
- Lecture 11: Time Complexity I.
- Lecture 12: Time Complexity II and Course Synthesis.

## Author

Basmala Mahdy