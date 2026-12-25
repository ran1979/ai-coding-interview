import time
import unittest

from mock.generate_network import large_network_rows, large_queries
from networks import network_from_rows
from planner import answer_queries, find_shortest, min_flights_to_connect

# Seconds allowed for answer_queries on the large mock batch.
PERFORMANCE_BUDGET_SECONDS = 3.0


class TestFindShortest(unittest.TestCase):

    def setUp(self):
        # A-B-C is 200 minutes; the direct A-C flight is 300 minutes.
        # The fewest-stops route is not the fastest one.
        self.net = network_from_rows([
            ("A", "B", 100),
            ("B", "C", 100),
            ("A", "C", 300),
        ])

    def test_prefers_total_time_over_stops(self):
        self.assertEqual(find_shortest(self.net, "A", "C"), (200, ["A", "B", "C"]))

    def test_direct_flight(self):
        self.assertEqual(find_shortest(self.net, "A", "B"), (100, ["A", "B"]))

    def test_same_airport(self):
        self.assertEqual(find_shortest(self.net, "A", "A"), (0, ["A"]))

    def test_unreachable_returns_none(self):
        net = network_from_rows([("A", "B", 50), ("C", "D", 50)])
        self.assertIsNone(find_shortest(net, "A", "D"))

    def test_unknown_airport_returns_none(self):
        self.assertIsNone(find_shortest(self.net, "A", "ZZZ"))


class TestAnswerQueries(unittest.TestCase):

    def test_small_batch_matches_find_shortest(self):
        net = network_from_rows([("A", "B", 100), ("B", "C", 100), ("A", "C", 300)])
        queries = [("A", "C"), ("C", "A"), ("A", "A"), ("A", "ZZZ")]
        expected = [find_shortest(net, s, t) for s, t in queries]
        self.assertEqual(answer_queries(net, queries), expected)

    # Uncomment these once you understand the requirements. Replace ??? with the
    # correct value. Do not change the assertion just to make it pass.

    # def test_results_keep_query_order(self):
    #     net = network_from_rows([("A", "B", 100), ("B", "C", 100), ("A", "C", 300)])
    #     self.assertEqual(
    #         answer_queries(net, [("A", "C"), ("C", "A"), ("A", "A")]),
    #         ???,
    #     )

    def test_large_batch_within_budget(self):
        codes, rows = large_network_rows()
        net = network_from_rows(rows)
        queries = large_queries(codes)

        start = time.perf_counter()
        results = answer_queries(net, queries)
        elapsed = time.perf_counter() - start

        self.assertEqual(len(results), len(queries))
        self.assertLess(
            elapsed,
            PERFORMANCE_BUDGET_SECONDS,
            f"answer_queries took {elapsed:.2f}s, budget is {PERFORMANCE_BUDGET_SECONDS}s",
        )


class TestMinFlightsToConnect(unittest.TestCase):

    def test_connected_network_needs_zero(self):
        net = network_from_rows([("A", "B", 10), ("B", "C", 10)])
        self.assertEqual(min_flights_to_connect(net), 0)

    def test_empty_network_needs_zero(self):
        self.assertEqual(min_flights_to_connect(network_from_rows([])), 0)

    def test_three_islands_need_two(self):
        net = network_from_rows([("A", "B", 10), ("C", "D", 10), ("E", "F", 10)])
        self.assertEqual(min_flights_to_connect(net), 2)

    # Uncomment these once you understand the requirements. Replace ??? with the
    # correct value. Do not change the assertion just to make it pass.

    # def test_airport_without_flights_is_its_own_island(self):
    #     net = network_from_rows([("A", "B", 10), ("C", "D", 10), ("E", "F", 10)])
    #     net.add_airport("X")
    #     self.assertEqual(min_flights_to_connect(net), ???)


if __name__ == "__main__":
    unittest.main()
