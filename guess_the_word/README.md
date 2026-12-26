# Guess the Word

## The business

This is a word-guessing game like Wordle. The game picks a secret five-letter word. The player
makes guesses. After each guess, the game says for every letter whether it is in the right place,
in the word but in another place, or not in the word at all. The player has six guesses to find
the word.

The product team wants an automatic player (a solver) that can find the word from the game's
feedback alone. It must stay within the guess limit and must run fast enough to use on a large
word list.

## How to run the tests

Standard-library Python 3 only. Nothing to install. Run from the `src` folder:

```bash
cd src
python3 -m unittest discover -p "*_test.py" -v   # everything
python3 -m unittest puzzle_test                  # game rules only
python3 -m unittest solver_test                  # solver only
python3 main.py                                  # demo
```

At the start, some tests fail because of a bug in the game rules, and the solver tests fail because
the solver is not written yet.

## Candidate steps

1. Read the code and understand the logic.
2. Run the tests and fix failures in the tests.
3. Uncomment the tests, replace `???` with the correct value, and make all tests pass.

## Rules

- Do not change the existing test assertions. You may uncomment tests and fill in `???`.
- Each method's exact contract is in its docstring.
- The solver must finish its performance test within its time budget.

## Done when

`python3 -m unittest discover -p "*_test.py" -v` is all green.
