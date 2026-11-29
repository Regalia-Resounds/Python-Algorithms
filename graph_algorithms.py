"""Graph traversal and shortest-path algorithms (BFS, DFS, Dijkstra)."""

from collections import deque
import heapq
from typing import Hashable, Mapping, Sequence, TypeVar

V = TypeVar("V", bound=Hashable)


def bfs(graph: Mapping[V, Sequence[V]], start: V) -> list[V]:
    """Return vertices in Breadth-First Search order starting at `start`.

    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    if start not in graph:
        return []

    visited: set[V] = {start}
    queue: deque[V] = deque([start])
    order: list[V] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph: Mapping[V, Sequence[V]], start: V) -> list[V]:
    """Return vertices in Depth-First Search order starting at `start`.

    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    if start not in graph:
        return []

    visited: set[V] = set()
    stack: list[V] = [start]
    order: list[V] = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in reversed(graph.get(node, ())):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def shortest_path_unweighted(graph: Mapping[V, Sequence[V]], start: V, goal: V) -> list[V]:
    """Return a shortest path from `start` to `goal` using BFS, or [] if unreachable."""
    if start not in graph or goal not in graph:
        return []
    if start == goal:
        return [start]

    parent: dict[V, V | None] = {start: None}
    queue: deque[V] = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, ()):
            if neighbor not in parent:
                parent[neighbor] = node
                if neighbor == goal:
                    return _reconstruct_path(parent, goal)
                queue.append(neighbor)
    return []


def dijkstra(graph: Mapping[V, Sequence[tuple[V, float]]], start: V) -> dict[V, float]:
    """Compute shortest distances from `start` in a non-negative weighted graph.

    Time Complexity: O((V + E) log V)
    Space Complexity: O(V)
    """
    if start not in graph:
        return {}

    distances: dict[V, float] = {start: 0.0}
    heap: list[tuple[float, int, V]] = [(0.0, 0, start)]
    counter = 1

    while heap:
        dist, _, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue
        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError("Dijkstra does not support negative edge weights")
            new_dist = dist + weight
            if new_dist < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, counter, neighbor))
                counter += 1

    return distances


def _reconstruct_path(parent: dict[V, V | None], goal: V) -> list[V]:
    path: list[V] = []
    curr: V | None = goal
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


if __name__ == "__main__":
    sample_graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("BFS:", bfs(sample_graph, "A"))
    print("DFS:", dfs(sample_graph, "A"))
    print("Shortest A->F:", shortest_path_unweighted(sample_graph, "A", "F"))
