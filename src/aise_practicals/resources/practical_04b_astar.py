"""
Practical 4b: A* Search.

Algorithm Explanation:
----------------------
A* Search combines Uniform Cost Search and Greedy Best-First Search using the
evaluation function:
    f(n) = g(n) + h(n)
where:
    - g(n) is the exact known cost from the start node to node n.
    - h(n) is the heuristic estimate of the remaining cost from n to the goal.

Admissible & Consistent Heuristics:
- Admissible: h(n) never overestimates the true minimum cost h*(n) to the goal
  (i.e., 0 <= h(n) <= h*(n)). Ensures A* is optimal in tree search.
- Consistent (Monotone): For every edge (n, n') with cost c(n, n'),
  h(n) <= c(n, n') + h(n'). Ensures A* never needs to re-expand closed nodes
  in graph search and guarantees optimality.

Complexity:
- Time Complexity : O(E log V) with a consistent heuristic on finite graphs
                    (exponential in worst case with weak heuristics).
- Space Complexity: O(V) for g_cost, parent maps, and priority queue.

Sample Graph & Heuristic Table:
-------------------------------
Edges:
    S->A(1), S->B(4), A->B(2), A->C(5), A->D(12), B->C(2), C->G(3), D->G(1)
Heuristics h(n):
    S: 7, A: 6, B: 4, C: 2, D: 1, G: 0
Start: S, Goal: G
Expected Output:
    Optimal Path: S -> A -> B -> C -> G
    Total Cost  : 8
"""

import heapq
from typing import Dict, List, Optional, Tuple


WeightedGraph = Dict[str, List[Tuple[str, float]]]
Heuristics = Dict[str, float]


def astar_search(
    graph: WeightedGraph,
    heuristics: Heuristics,
    start: str,
    goal: str,
) -> Tuple[Optional[List[str]], float]:
    """
    Find an optimal path from start to goal using A* search.

    Args:
        graph: Weighted adjacency list mapping node -> [(neighbor, cost)].
        heuristics: Mapping node -> heuristic estimate h(node).
        start: Start node label.
        goal: Goal node label.

    Returns:
        (path, total_cost) if reachable, else (None, float('inf')).
    """
    if start not in graph or goal not in graph:
        raise ValueError("Both start and goal must exist in the graph.")

    for node, edges in graph.items():
        for neighbor, weight in edges:
            if weight < 0:
                raise ValueError(f"Negative edge cost on {node} -> {neighbor} is not allowed.")

    # Priority queue items: (f(n), g(n), node)
    pq: List[Tuple[float, float, str]] = [(heuristics.get(start, 0.0), 0.0, start)]
    g_cost: Dict[str, float] = {start: 0.0}
    parent: Dict[str, Optional[str]] = {start: None}

    while pq:
        _, current_g, current = heapq.heappop(pq)

        if current_g > g_cost.get(current, float("inf")):
            continue

        if current == goal:
            path: List[str] = []
            node: Optional[str] = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, current_g

        for neighbor, weight in graph.get(current, []):
            tentative_g = current_g + weight
            if tentative_g < g_cost.get(neighbor, float("inf")):
                g_cost[neighbor] = tentative_g
                parent[neighbor] = current
                f_score = tentative_g + heuristics.get(neighbor, 0.0)
                heapq.heappush(pq, (f_score, tentative_g, neighbor))

    return None, float("inf")


def get_sample_problem() -> Tuple[WeightedGraph, Heuristics]:
    """Return a sample graph with an admissible and consistent heuristic table."""
    graph: WeightedGraph = {
        "S": [("A", 1), ("B", 4)],
        "A": [("B", 2), ("C", 5), ("D", 12)],
        "B": [("C", 2)],
        "C": [("G", 3)],
        "D": [("G", 1)],
        "G": [],
    }
    heuristics: Heuristics = {
        "S": 7,
        "A": 6,
        "B": 4,
        "C": 2,
        "D": 1,
        "G": 0,
    }
    return graph, heuristics


def main() -> None:
    """Run A* Search on the sample graph."""
    print("=== Practical 4b: A* Search ===")
    graph, heuristics = get_sample_problem()

    print("Heuristic Table h(n):", heuristics)
    start = input("Enter start node (default S): ").strip() or "S"
    goal = input("Enter goal node (default G): ").strip() or "G"

    try:
        path, total_cost = astar_search(graph, heuristics, start, goal)
        if path is None:
            print(f"\nNo path found from '{start}' to '{goal}'.")
        else:
            formatted_cost = int(total_cost) if total_cost.is_integer() else total_cost
            print("\nOptimal Path Found:")
            print("  Path      :", " -> ".join(path))
            print(f"  Total Cost: {formatted_cost}")
    except ValueError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
