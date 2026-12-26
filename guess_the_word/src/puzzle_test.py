import unittest

from puzzle import Match, Puzzle


class TestFeedback(unittest.TestCase):

    def test_exact_guess_is_all_yes(self):
        self.assertEqual(Puzzle("apple")._check_guess("apple"), [Match.YES] * 5)

    def test_letter_in_wrong_place_is_move(self):
        # "e" is in "apple" but not at position 0.
        self.assertEqual(
            Puzzle("apple")._check_guess("eeeee")[0], Match.MOVE
        )

    def test_missing_letter_is_no(self):
        self.assertEqual(Puzzle("apple")._check_guess("crane")[1], Match.NO)

    def test_mixed_feedback(self):
        # answer a p p l e, guess m a p l e: m=NO, a=MOVE, p=YES, l=YES, e=YES
        self.assertEqual(
            Puzzle("apple")._check_guess("maple"),
            [Match.NO, Match.MOVE, Match.YES, Match.YES, Match.YES],
        )


class TestGameFlow(unittest.TestCase):

    def test_correct_guess_wins(self):
        puzzle = Puzzle("apple")
        puzzle.guess("apple")
        self.assertTrue(puzzle.won)
        self.assertFalse(puzzle.lost)

    def test_wrong_guess_is_counted(self):
        puzzle = Puzzle("apple")
        puzzle.guess("crane")
        self.assertEqual(puzzle.num_guesses, 1)
        self.assertFalse(puzzle.won)

    def test_wrong_length_is_rejected(self):
        with self.assertRaises(ValueError):
            Puzzle("apple").guess("pear")

    def test_no_guess_after_game_is_won(self):
        puzzle = Puzzle("apple")
        puzzle.guess("apple")
        with self.assertRaises(ValueError):
            puzzle.guess("crane")

    def test_lost_after_six_wrong_guesses(self):
        puzzle = Puzzle("apple")
        for word in ["crane", "slate", "trace", "beach", "chair", "bread"]:
            puzzle.guess(word)
        self.assertTrue(puzzle.lost)

    # Uncomment once you understand the requirements. Replace ??? with the correct
    # value. Do not change the assertion just to make it pass.

    # def test_repeated_letters_in_guess(self):
    #     # answer a p p l e, guess p p p p p
    #     self.assertEqual(
    #         Puzzle("apple")._check_guess("ppppp"),
    #         ???,
    #     )

    # def test_win_count(self):
    #     puzzle = Puzzle("apple")
    #     puzzle.guess("crane")
    #     puzzle.guess("slate")
    #     puzzle.guess("apple")
    #     self.assertEqual(puzzle.num_guesses, ???)


if __name__ == "__main__":
    unittest.main()
