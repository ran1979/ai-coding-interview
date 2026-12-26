import time
import unittest

from dictionary import Dictionary
from mock.generate_words import large_word_list
from puzzle import Puzzle
from solver import Solver

# Seconds allowed for the solver to finish one large-dictionary puzzle.
PERFORMANCE_BUDGET_SECONDS = 3.0


class TestSolver(unittest.TestCase):

    # Uncomment once you understand the requirements. Replace ??? with the correct
    # value. Do not change the assertion just to make it pass.

    # def test_single_candidate_is_solved_in_one_guess(self):
    #     puzzle = Puzzle("crane")
    #     puzzle.eligible_words = Dictionary(["crane"])
    #     self.assertEqual(Solver().solve(puzzle), ???)

    # def test_solver_reports_the_guesses_it_made(self):
    #     puzzle = Puzzle("slate")
    #     puzzle.eligible_words = Dictionary(["crane", "slate", "trace"])
    #     guesses = Solver().solve(puzzle)
    #     self.assertEqual(guesses, puzzle.num_guesses)
    #     self.assertTrue(puzzle.won)

    pass


class TestSolverPerformance(unittest.TestCase):

    def test_large_dictionary_within_budget(self):
        words = large_word_list()
        puzzle = Puzzle(words[len(words) // 2])
        puzzle.eligible_words = Dictionary(words)

        start = time.perf_counter()
        Solver().solve(puzzle)
        elapsed = time.perf_counter() - start

        self.assertLess(
            elapsed,
            PERFORMANCE_BUDGET_SECONDS,
            f"solve took {elapsed:.2f}s, budget is {PERFORMANCE_BUDGET_SECONDS}s",
        )
        self.assertTrue(puzzle.won)


if __name__ == "__main__":
    unittest.main()
