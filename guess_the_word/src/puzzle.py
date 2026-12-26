from enum import Enum

from dictionary import Dictionary


class Match(Enum):
    YES = "YES"    # right letter, right position
    NO = "NO"      # letter does not appear in the answer
    MOVE = "MOVE"  # letter appears in the answer, but in another position


def score(guess, answer):
    """Feedback for one guess against the answer: a list of Match, one per position.

    MOVE means the letter appears somewhere else in the answer. Repeated
    letters are not counted, so every guess letter can be marked MOVE.
    """
    guess_chars = list(guess)
    answer_chars = list(answer)
    result = [Match.NO] * len(answer_chars)

    for idx in range(len(answer_chars)):
        if guess_chars[idx] == answer_chars[idx]:
            result[idx] = Match.YES
        else:
            for others in range(len(answer_chars)):
                if guess_chars[idx] == answer_chars[others]:
                    result[idx] = Match.MOVE
                    break
    return result


class Puzzle:
    max_guesses = 6

    def __init__(self, answer):
        self.answer = list(answer)
        self.eligible_words = Dictionary.get_test_dictionary()
        self._won = False
        self.lost = False
        self._num_guesses = 0

    @property
    def won(self):
        return self._won

    @property
    def num_guesses(self):
        return self._num_guesses

    def answer_length(self):
        return len(self.answer)

    def _check_guess(self, guess):
        return score(guess, self.answer)

    def guess(self, word):
        """Play one guess and return its feedback (a list of Match).

        Raises ValueError if the game is already over or the word has the wrong length.
        The game is won when every position is YES. It is lost when the guess
        limit (max_guesses) is used up without a win.
        """
        if self._won or self.lost:
            raise ValueError("the game is over")
        if len(word) != self.answer_length():
            raise ValueError(f"guess must have {self.answer_length()} letters")

        self._num_guesses += 1
        feedback = self._check_guess(word)
        if all(match == Match.YES for match in feedback):
            self._won = True
        elif self._num_guesses > self.max_guesses:
            self.lost = True
        return feedback
