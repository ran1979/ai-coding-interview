"""Plays a Puzzle automatically, using only the feedback it gets back."""


class Solver:

    def solve(self, puzzle):
        """Play `puzzle` until it is won or lost. Return the number of guesses made.

        Guesses must come from puzzle.eligible_words. Use the feedback from each
        guess (puzzle.guess returns it) to rule out words that cannot be the
        answer. Use `score(guess, answer)` from puzzle.py to test a candidate
        against a guess you have already made.
        """
        raise NotImplementedError("Solver.solve is not implemented yet")
