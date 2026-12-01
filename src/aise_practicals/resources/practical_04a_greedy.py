"""
Practical 4a: Greedy Best-First Search.

Algorithm Explanation:
----------------------
Greedy Best-First Search (GBFS) is an informed search algorithm that always
expands the node that appears closest to the goal according to the heuristic
function h(n) alone:
    f(n) = h(n)

IMPORTANT LIMITATION (Non-Optimality):
Because GBFS ignores the actual path cost g(n) already incurred from the start,
it can follow a path that looks promising locally (small h(n)) but has high
edge weights, resulting in a *suboptimal* total path cost.

Complexity:
- Time Complexity : O((V + E) log V) on finite graphs with a visited set
                    (worst-case O(b^m) in state-space trees).
- Space Complexity: O(V) for the priority queue, visited set, and parent map.

Sample Input & Expected Output:
-------------------------------
Sample Graph:
    S --1--> A (h=4), S --2--> B (h=1)
    A --2--> G (h=0)
    B --9--> G (h=0)
Start: S, Goal: G
Expected Output:
    Visited Order : S -> B -> G
    Resulting Path: S -> B -> G
    Path Cost     : 11  (Note: Optimal path S -> A -> G costs 3!)
"""

import heapq
from typing import Dict, List, Optional, Set, Tuple


WeightedGraph = Dict[str, List[Tuple[str, float]]]
Heuristics = Dict[str, float]


def greedy_best_first_search(
    graph: WeightedGraph,
    heuristics: Heuristics,
    start: str,
    goal: str,
) -> Tuple[List[str], Optional[List[str]], float]:
    """
    Perform Greedy Best-First Search ordered solely by h(n).

    Returns:
        (visited_order, path, total_path_cost)
    """
    if start not in graph or goal not in graph:
        raise ValueError("Both start and goal must exist in the graph.")
    if start not in heuristics:
        raise ValueError(f"Missing heuristic value for '{start}'.")

    # Priority queue stores (h(n), node)
    pq: List[Tuple[float, str]] = [(heuristics[start], start)]
    visited: Set[str] = set()
    visited_order: List[str] = []
    parent: Dict[str, Optional[str]] = {start: None}
    cost_to: Dict[str, float] = {start: 0.0}

    while pq:
        _, current = heapq.heappop(pq)
        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            path: List[str] = []
            node: Optional[str] = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return visited_order, path, cost_to[goal]

        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                if neighbor not in parent:
                    parent[neighbor] = current
                    cost_to[neighbor] = cost_to[current] + weight
                heapq.heappush(pq, (heuristics.get(neighbor, float("inf")), neighbor))

    return visited_order, None, float("inf")


def get_sample_problem() -> Tuple[WeightedGraph, Heuristics]:
    """Return a graph where Greedy Best-First Search finds a suboptimal path."""
    graph: WeightedGraph = {
        "S": [("A", 1), ("B", 2)],
        "A": [("G", 2)],
        "B": [("G", 9)],
        "G": [],
    }
    heuristics: Heuristics = {
        "S": 5,
        "A": 4,
        "B": 1,  # Looks closer to G, but edge B->G has high cost 9
        "G": 0,
    }
    return graph, heuristics


def main() -> None:
    """Run Greedy Best-First Search on the sample graph."""
    print("=== Practical 4a: Greedy Best-First Search ===")
    graph, heuristics = get_sample_problem()

    print("Heuristic Table h(n):", heuristics)
    start = input("Enter start node (default S): ").strip() or "S"
    goal = input("Enter goal node (default G): ").strip() or "G"

    try:
        visited_order, path, cost = greedy_best_first_search(graph, heuristics, start, goal)
        print("\nVisited Nodes :", " -> ".join(visited_order))
        if path is None:
            print(f"No path found from '{start}' to '{goal}'.")
        else:
            formatted_cost = int(cost) if cost.is_integer() else cost
            print("Resulting Path:", " -> ".join(path))
            print("Path Cost     :", formatted_cost)
            print(
                "\nNote: Greedy Best-First Search does NOT guarantee an optimal path "
                "because it ignores actual cost g(n) and only considers h(n)."
            )
    except ValueError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
