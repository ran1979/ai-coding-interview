"""A set of valid words the puzzle can use."""

TEST_WORDS = [
    "apple", "pleas", "ample", "maple", "crane", "slate", "trace",
    "beach", "peach", "chair", "bread", "stone", "flute", "grape", "pilot",
]


class Dictionary:

    def __init__(self, words):
        """Keep the unique words, lower-cased, in their original order."""
        self._words = list(dict.fromkeys(word.lower() for word in words))

    def words(self):
        """All words in the dictionary, as a new list."""
        return list(self._words)

    def __len__(self):
        return len(self._words)

    def __contains__(self, word):
        return word.lower() in self._words

    @staticmethod
    def get_test_dictionary():
        """Small, fixed dictionary of five-letter words used by the tests and by Puzzle."""
        return Dictionary(TEST_WORDS)
