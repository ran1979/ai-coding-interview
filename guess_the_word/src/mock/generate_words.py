"""Deterministic mock data for the performance test: a large five-letter word list."""

import random
import string


def large_word_list(count=3000, length=5, seed=3):
    """Return `count` unique lower-case words of the given length, sorted."""
    rng = random.Random(seed)
    words = set()
    while len(words) < count:
        words.add("".join(rng.choice(string.ascii_lowercase) for _ in range(length)))
    return sorted(words)
