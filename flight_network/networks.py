"""Helpers that build a FlightNetwork from outside data (lists or CSV files)."""

import csv

from flight_network import FlightNetwork


def network_from_rows(rows):
    """Build a network from (origin, destination, minutes) rows.

    Codes are stripped and upper-cased. minutes may be an int or a numeric string.
    """
    network = FlightNetwork()
    for origin, destination, minutes in rows:
        network.add_flight(origin.strip().upper(), destination.strip().upper(), int(minutes))
    return network


def load_network_csv(path):
    """Build a network from a CSV file with the header: origin,destination,minutes."""
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        return network_from_rows(
            (row["origin"], row["destination"], row["minutes"]) for row in reader
        )
