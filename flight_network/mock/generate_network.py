"""Deterministic mock data for the performance test.

The network is large and fully connected. The queries come from a small set
of origin airports, so a solution that reuses work per origin is much faster
than one that searches the whole network again for every query.
"""

import random


def large_network_rows(airports=1500, flights=6000, seed=42):
    """Return (airport_codes, rows) where rows are (origin, destination, minutes)."""
    rng = random.Random(seed)
    codes = [f"AP{i:04d}" for i in range(airports)]
    seen = set()
    rows = []

    def add(a, b):
        key = (min(a, b), max(a, b))
        if a == b or key in seen:
            return
        seen.add(key)
        rows.append((a, b, rng.randint(30, 600)))

    # A chain links every airport, so the whole network is connected.
    for i in range(1, airports):
        add(codes[i - 1], codes[i])
    while len(rows) < flights:
        add(rng.choice(codes), rng.choice(codes))
    return codes, rows


def large_queries(codes, count=6000, sources=30, seed=7):
    """Return count (source, target) pairs drawn from only `sources` origins."""
    rng = random.Random(seed)
    origins = rng.sample(codes, sources)
    return [(rng.choice(origins), rng.choice(codes)) for _ in range(count)]
