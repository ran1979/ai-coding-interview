# Hints (interviewer only)

## 1. `test_lost_after_six_wrong_guesses` fails
- **Cause:** `guess()` sets `lost` only when the guess count is greater than `max_guesses`, so the game is lost one guess late.
- **Fix:** in `puzzle.py`, use `>=`.

## 2. Solver tests fail
- `Solver.solve` raises `NotImplementedError`.
- **Fix:** guess only from `puzzle.eligible_words`. After each guess, keep only words that would have given the same feedback, using `score(guess, word)`. Stop when `puzzle.won` or `puzzle.lost`. Return `puzzle.num_guesses`.

## 3. `test_large_dictionary_within_budget` fails
- **Cause:** the solver is not written yet. A naive approach that scores every candidate against every other candidate on each step is far too slow for 3000 words.
- **Fix:** each step, score only the one guess against the remaining candidates, and filter them down. Do not compare all candidate pairs.

## 4. Commented-out tests
- Repeated letters: `[MOVE, YES, YES, MOVE, MOVE]`.
- Win count: `3`.
- Single candidate: `1`.
- Reports guesses: no fixed number. The test checks that the return value equals `num_guesses` and that the game is won.
