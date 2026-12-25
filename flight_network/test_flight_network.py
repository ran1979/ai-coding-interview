import unittest

from flight_network import FlightNetwork
from networks import network_from_rows


class TestFlightNetwork(unittest.TestCase):

    def test_add_flight_creates_airports(self):
        net = FlightNetwork()
        net.add_flight("JFK", "LHR", 420)
        self.assertTrue(net.has_airport("JFK"))
        self.assertTrue(net.has_airport("LHR"))
        self.assertEqual(net.airports(), ["JFK", "LHR"])

    def test_flights_are_two_way(self):
        net = FlightNetwork()
        net.add_flight("JFK", "LHR", 420)
        self.assertEqual(net.neighbors("JFK"), {"LHR": 420})
        self.assertEqual(net.neighbors("LHR"), {"JFK": 420})

    def test_neighbors_keep_all_flights(self):
        net = FlightNetwork()
        net.add_flight("JFK", "LHR", 420)
        net.add_flight("JFK", "CDG", 450)
        net.add_flight("JFK", "FRA", 460)
        self.assertEqual(net.neighbors("JFK"), {"LHR": 420, "CDG": 450, "FRA": 460})

    def test_neighbors_of_unknown_airport_is_empty(self):
        self.assertEqual(FlightNetwork().neighbors("XXX"), {})

    def test_airports_are_sorted(self):
        net = network_from_rows([("TLV", "AMS", 300), ("BER", "TLV", 280)])
        self.assertEqual(net.airports(), ["AMS", "BER", "TLV"])

    def test_flights_listed_once(self):
        net = network_from_rows([("JFK", "LHR", 420), ("LHR", "CDG", 60)])
        flights = net.flights()
        self.assertEqual(len(flights), 2)
        self.assertEqual(
            [(f.origin, f.destination, f.minutes) for f in flights],
            [("JFK", "LHR", 420), ("LHR", "CDG", 60)],
        )

    def test_add_flight_rejects_non_positive_minutes(self):
        with self.assertRaises(ValueError):
            FlightNetwork().add_flight("JFK", "LHR", 0)

    def test_add_flight_rejects_same_airport(self):
        with self.assertRaises(ValueError):
            FlightNetwork().add_flight("JFK", "JFK", 10)

    # Uncomment these once you understand the requirements. Replace ??? with the
    # correct value. Do not change the assertion just to make it pass.

    # def test_reversed_flight_replaces_duration(self):
    #     net = FlightNetwork()
    #     net.add_flight("JFK", "LHR", 100)
    #     net.add_flight("LHR", "JFK", 90)
    #     self.assertEqual(net.neighbors("JFK"), {"LHR": ???})
    #     self.assertEqual(len(net.flights()), ???)


if __name__ == "__main__":
    unittest.main()
