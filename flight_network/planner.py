"""Route planning over a FlightNetwork."""

import heapq
from math import inf


def find_shortest(network, source, target):
    """Shortest total flight time from source to target, and the route taken.

    Time is measured in minutes, not number of stops.
    Returns (minutes, [source, ..., target]).
    Returns (0, [source]) when source == target.
    Returns None if either airport is unknown or target cannot be reached.
    """
    if not network.has_airport(source) or not network.has_airport(target):
        return None

    best = {source: 0}
    came_from = {}
    heap = [(0, source)]
    settled = set()

    while heap:
        minutes, airport = heapq.heappop(heap)
        if airport in settled:
            continue
        settled.add(airport)
        if airport == target:
            break
        for neighbor, leg in network.neighbors(airport).items():
            candidate = minutes + leg
            if candidate < best.get(neighbor, inf):
                best[neighbor] = candidate
                came_from[neighbor] = airport
                heapq.heappush(heap, (candidate, neighbor))

    if target not in settled:
        return None

    route = [target]
    while route[-1] != source:
        route.append(came_from[route[-1]])
    route.reverse()
    return best[target], route


def answer_queries(network, queries):
    """Answer a batch of shortest-route queries.

    queries is a list of (source, target) pairs. Returns a list with one result
    per query, in the same order, each exactly what find_shortest returns for
    that pair (None, or (minutes, route)).
    """
    return [find_shortest(network, source, target) for source, target in queries]


def min_flights_to_connect(network):
    """Fewest new two-way flights to add so every airport can reach every other.

    Airports with no flights count as their own island. Returns 0 for an empty
    network or a network that is already fully connected.
    """
    unvisited = set(network.airports())
    islands = 0
    while unvisited:
        islands += 1
        start = unvisited.pop()
        stack = [start]
        while stack:
            airport = stack.pop()
            for neighbor in network.neighbors(airport):
                if neighbor in unvisited:
                    unvisited.remove(neighbor)
                    stack.append(neighbor)
    return max(islands - 1, 0)
