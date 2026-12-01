"""
Practical 2b: Depth-First Search (DFS).

Algorithm Explanation:
----------------------
Depth-First Search explores as far as possible along each branch before
backtracking. It can be implemented recursively (using the call stack) or
iteratively with an explicit stack. A `visited` set prevents infinite loops
when the graph contains cycles.

Complexity:
- Time Complexity : O(V + E), where V = vertices and E = edges.
- Space Complexity: O(V) for the visited set and recursion/explicit stack.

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
Expected Traversal Order (Recursive):
    A -> B -> D -> E -> F -> C
"""

from typing import Dict, List, Optional, Set


Graph = Dict[str, List[str]]


def dfs_recursive(
    graph: Graph,
    start: str,
    visited: Optional[Set[str]] = None,
    order: Optional[List[str]] = None,
) -> List[str]:
    """
    Perform recursive Depth-First Search on an adjacency-list graph.

    Args:
        graph: Mapping from each vertex to its list of neighbors.
        start: Starting vertex label.
        visited: Set of already visited vertices.
        order: Accumulated traversal order.

    Returns:
        List of vertices in DFS traversal order.
    """
    if not graph:
        raise ValueError("Graph cannot be empty.")
    if start not in graph:
        raise ValueError(f"Start vertex '{start}' is not present in the graph.")

    if visited is None:
        visited = set()
    if order is None:
        order = []

    visited.add(start)
    order.append(start)

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)

    return order


def get_sample_graph() -> Graph:
    """Return a sample undirected graph containing cycles."""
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
    """Run DFS on either the sample graph or a user-defined graph."""
    print("=== Practical 2b: Depth-First Search (DFS) ===")
    choice = input("Use sample graph? [Y/n]: ").strip().lower()

    try:
        graph = get_sample_graph() if choice in ("", "y", "yes") else read_user_graph()
        print("\nGraph Adjacency List:")
        for vertex, neighbors in graph.items():
            print(f"  {vertex}: {neighbors}")

        start = input("\nEnter starting vertex (default A): ").strip() or "A"
        order = dfs_recursive(graph, start)
        print("\nDFS Traversal Order:")
        print("  " + " -> ".join(order))
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
