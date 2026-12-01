"""
Practical 2a: Breadth-First Search (BFS).

Algorithm Explanation:
----------------------
Breadth-First Search explores a graph level by level starting from a source
vertex. It uses a FIFO queue (collections.deque) to visit all immediate
neighbors of the current vertex before moving to vertices at the next depth.
A `visited` set ensures cycles are handled safely without revisiting nodes.

Complexity:
- Time Complexity : O(V + E), where V = vertices and E = edges.
- Space Complexity: O(V) for the queue and visited set.

Sample Input & Expected Output:
-------------------------------
Sample Graph (Adjacency List):
    A: [B, C]
    B: [A, D, E]
    C: [A, F]
    D: [B]
    E: [B, F]
    F: [C, E]
Start Vertex: A
Expected Traversal Order:
    A -> B -> C -> D -> E -> F
"""

from collections import deque
from typing import Deque, Dict, List, Set


Graph = Dict[str, List[str]]


def bfs(graph: Graph, start: str) -> List[str]:
    """
    Perform Breadth-First Search on an adjacency-list graph.

    Args:
        graph: Mapping from each vertex to its list of neighbor vertices.
        start: Starting vertex label.

    Returns:
        List of vertices in BFS traversal order.
    """
    if not graph:
        raise ValueError("Graph cannot be empty.")
    if start not in graph:
        raise ValueError(f"Start vertex '{start}' is not present in the graph.")

    visited: Set[str] = {start}
    queue: Deque[str] = deque([start])
    traversal_order: List[str] = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def get_sample_graph() -> Graph:
    """Return a sample undirected graph containing a cycle (A-B-E-F-C-A)."""
    return {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }


def read_user_graph() -> Graph:
    """Read an adjacency-list graph interactively from standard input."""
    raw_count = input("Enter number of vertices: ").strip()
    if not raw_count.isdigit() or int(raw_count) <= 0:
        raise ValueError("Number of vertices must be a positive integer.")

    graph: Graph = {}
    for _ in range(int(raw_count)):
        vertex = input("Vertex name: ").strip()
        if not vertex:
            raise ValueError("Vertex name cannot be empty.")
        neighbors_raw = input(f"Neighbors of {vertex} (space-separated, blank if none): ").strip()
        graph[vertex] = neighbors_raw.split() if neighbors_raw else []
    return graph


def main() -> None:
    """Run BFS on either the sample graph or a user-defined graph."""
    print("=== Practical 2a: Breadth-First Search (BFS) ===")
    choice = input("Use sample graph? [Y/n]: ").strip().lower()

    try:
        graph = get_sample_graph() if choice in ("", "y", "yes") else read_user_graph()
        print("\nGraph Adjacency List:")
        for vertex, neighbors in graph.items():
            print(f"  {vertex}: {neighbors}")

        start = input("\nEnter starting vertex (default A): ").strip() or "A"
        order = bfs(graph, start)
        print("\nBFS Traversal Order:")
        print("  " + " -> ".join(order))
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
