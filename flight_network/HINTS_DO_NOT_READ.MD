# Hints (interviewer only)

## 1. `test_flights_listed_once` fails: `4 != 2`
- **What failed:** `flights()` returns each two-way flight twice (A→B and B→A).
- **Fix:** in `flight_network.py` `flights()`, only keep pairs where `origin < destination`.

## 2. `test_large_batch_within_budget` fails: `8.7s, budget is 3.0s`
- **What failed:** `answer_queries` runs a full search for every query (6000 queries from only 30 origins).
- **Fix:** cache one search result per origin and reuse it for all queries from that origin. Answers stay identical.

## 3. Commented-out tests
- Reversed flight: `{"LHR": 90}` and `1` flight. The newer duration replaces the old one.
- Query order: results come back in query order, `[(200, ['A','B','C']), (200, ['C','B','A']), (0, ['A'])]`.
- Airport with no flights counts as its own island: `3`.
