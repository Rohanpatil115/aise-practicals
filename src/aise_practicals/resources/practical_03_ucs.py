"""
Practical 3: Uniform Cost Search (UCS).

Algorithm Explanation:
----------------------
Uniform Cost Search finds the least-cost path from a source node to a
destination node in a weighted graph with non-negative edge weights.
It expands the node with the smallest cumulative path cost g(n) using a
min-heap priority queue (`heapq`), maintaining best-known costs and parent
pointers to reconstruct the optimal path. Negative edge weights are rejected
because UCS assumes path cost never decreases along an edge.

Complexity:
- Time Complexity : O((V + E) log V) using a binary min-heap.
- Space Complexity: O(V) for best_cost, parent maps, and priority queue.

Sample Input & Expected Output:
-------------------------------
Sample Weighted Graph:
    A --2--> B, A --1--> C
    B --5--> D, B --2--> E
    C --3--> E, C --4--> F
    D --1--> G
    E --3--> G
    F --2--> G
Source: A, Destination: G
Expected Output:
    Least-Cost Path: A -> C -> E -> G
    Total Cost     : 7
"""

import heapq
from typing import Dict, List, Optional, Tuple


WeightedGraph = Dict[str, List[Tuple[str, float]]]


def uniform_cost_search(
    graph: WeightedGraph,
    source: str,
    destination: str,
) -> Tuple[Optional[List[str]], float]:
    """
    Find the least-cost path from source to destination using UCS.

    Args:
        graph: Adjacency list mapping node -> list of (neighbor, edge_cost).
        source: Starting node.
        destination: Target node.

    Returns:
        (path, total_cost) if reachable, else (None, float('inf')).
    """
    if source not in graph:
        raise ValueError(f"Source node '{source}' is not in the graph.")
    if destination not in graph:
        raise ValueError(f"Destination node '{destination}' is not in the graph.")

    # Validate non-negative edge costs across the graph
    for node, edges in graph.items():
        for neighbor, weight in edges:
            if weight < 0:
                raise ValueError(
                    f"Negative edge cost ({weight}) found on edge {node} -> {neighbor}. "
                    "UCS requires non-negative edge weights."
                )

    # Priority queue items: (cumulative_cost, node)
    pq: List[Tuple[float, str]] = [(0.0, source)]
    best_cost: Dict[str, float] = {source: 0.0}
    parent: Dict[str, Optional[str]] = {source: None}

    while pq:
        current_cost, current_node = heapq.heappop(pq)

        # Skip stale heap entries that are worse than our best known cost
        if current_cost > best_cost.get(current_node, float("inf")):
            continue

        if current_node == destination:
            path: List[str] = []
            node: Optional[str] = destination
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, current_cost

        for neighbor, weight in graph.get(current_node, []):
            new_cost = current_cost + weight
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                parent[neighbor] = current_node
                heapq.heappush(pq, (new_cost, neighbor))

    return None, float("inf")


def get_sample_graph() -> WeightedGraph:
    """Return a sample weighted directed graph."""
    return {
        "A": [("B", 2), ("C", 1)],
        "B": [("D", 5), ("E", 2)],
        "C": [("E", 3), ("F", 4)],
        "D": [("G", 1)],
        "E": [("G", 3)],
        "F": [("G", 2)],
        "G": [],
    }


def main() -> None:
    """Run Uniform Cost Search on the sample weighted graph."""
    print("=== Practical 3: Uniform Cost Search (UCS) ===")
    graph = get_sample_graph()
    print("Weighted Graph:")
    for node, edges in graph.items():
        print(f"  {node}: {edges}")

    source = input("\nEnter source node (default A): ").strip() or "A"
    destination = input("Enter destination node (default G): ").strip() or "G"

    try:
        path, cost = uniform_cost_search(graph, source, destination)
        if path is None:
            print(f"\nDestination '{destination}' is unreachable from '{source}'.")
        else:
            formatted_cost = int(cost) if cost.is_integer() else cost
            print("\nLeast-Cost Path Found:")
            print("  Path      :", " -> ".join(path))
            print(f"  Total Cost: {formatted_cost}")
    except ValueError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
