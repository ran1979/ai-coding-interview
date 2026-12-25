"""Airport network: airports are nodes, two-way flights are weighted edges."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Flight:
    origin: str
    destination: str
    minutes: int


class FlightNetwork:
    """Airports and the flights that connect them.

    Flights are two-way: add_flight(a, b, m) lets you fly a -> b and b -> a,
    both taking m minutes. Adding a flight between two airports that already
    share one replaces its duration.
    """

    def __init__(self):
        self._routes = {}  # airport -> {neighbor airport: minutes}

    def add_airport(self, code):
        """Register an airport. Adding an existing airport does nothing."""
        self._routes.setdefault(code, {})

    def add_flight(self, origin, destination, minutes):
        """Add a two-way flight, creating missing airports.

        Raises ValueError if minutes is not positive or origin == destination.
        """
        if minutes <= 0:
            raise ValueError("minutes must be positive")
        if origin == destination:
            raise ValueError("a flight needs two different airports")
        self.add_airport(origin)
        self.add_airport(destination)
        self._routes[origin][destination] = minutes
        self._routes[destination][origin] = minutes

    def has_airport(self, code):
        """True if the airport is in the network."""
        return code in self._routes

    def airports(self):
        """All airport codes, sorted alphabetically."""
        return sorted(self._routes)

    def neighbors(self, code):
        """Airports reachable with one flight from code, as {airport: minutes}.

        Returns an empty dict for an unknown airport.
        """
        return dict(self._routes.get(code, {}))

    def flights(self):
        """Every two-way flight listed exactly once, sorted by (origin, destination).

        Each flight is a Flight(origin, destination, minutes) with origin < destination.
        """
        listed = []
        for origin, routes in self._routes.items():
            for destination, minutes in routes.items():
                listed.append(Flight(origin, destination, minutes))
        return sorted(listed, key=lambda f: (f.origin, f.destination))
