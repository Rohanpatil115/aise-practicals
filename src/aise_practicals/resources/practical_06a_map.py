"""
Practical 6a: Constraint Satisfaction Problem (CSP) — Map Coloring.

CSP Formulation:
----------------
1. Variables: Map regions (e.g., Australian states: WA, NT, SA, Q, NSW, V, T).
2. Domains  : Available colors for each region, e.g., {'Red', 'Green', 'Blue'}.
3. Constraints: Adjacent regions cannot have the same color:
       for every edge (X, Y), color(X) != color(Y).

Algorithm Explanation:
----------------------
Recursive Backtracking assigns one variable at a time and checks consistency
against already-assigned neighbors. If a conflict occurs or a dead end is
reached, it backtracks and tries the next color.

Minimum Remaining Values (MRV) Heuristic:
When `use_mrv=True`, the solver picks the unassigned variable with the fewest
legal colors remaining, pruning failed branches early.

Complexity:
- Time Complexity : O(d^n) worst-case, where d = domain size, n = variables.
- Space Complexity: O(n) for recursion stack and assignment dictionary.

Sample Output:
--------------
Valid Map Coloring Assignment (with MRV):
    WA  : Red
    NT  : Green
    SA  : Blue
    Q   : Red
    NSW : Green
    V   : Red
    T   : Red
"""

from typing import Dict, List, Optional


Adjacency = Dict[str, List[str]]
Assignment = Dict[str, str]


def is_consistent(
    region: str,
    color: str,
    assignment: Assignment,
    neighbors: Adjacency,
) -> bool:
    """Return True if assigning `color` to `region` violates no neighbor constraint."""
    for adj in neighbors.get(region, []):
        if assignment.get(adj) == color:
            return False
    return True


def select_unassigned_variable(
    variables: List[str],
    domains: Dict[str, List[str]],
    assignment: Assignment,
    neighbors: Adjacency,
    use_mrv: bool = True,
) -> Optional[str]:
    """Select the next unassigned region, optionally using the MRV heuristic."""
    unassigned = [v for v in variables if v not in assignment]
    if not unassigned:
        return None
    if not use_mrv:
        return unassigned[0]

    def legal_count(var: str) -> int:
        return sum(
            1 for c in domains[var] if is_consistent(var, c, assignment, neighbors)
        )

    return min(unassigned, key=legal_count)


def backtrack_map_coloring(
    variables: List[str],
    domains: Dict[str, List[str]],
    neighbors: Adjacency,
    assignment: Optional[Assignment] = None,
    use_mrv: bool = True,
) -> Optional[Assignment]:
    """Solve the Map Coloring CSP using recursive backtracking."""
    if assignment is None:
        assignment = {}

    if len(assignment) == len(variables):
        return dict(assignment)

    var = select_unassigned_variable(variables, domains, assignment, neighbors, use_mrv)
    if var is None:
        return None

    for color in domains.get(var, []):
        if is_consistent(var, color, assignment, neighbors):
            assignment[var] = color
            result = backtrack_map_coloring(variables, domains, neighbors, assignment, use_mrv)
            if result is not None:
                return result
            del assignment[var]

    return None


def get_australia_map() -> tuple[List[str], Dict[str, List[str]], Adjacency]:
    """Return variables, domains, and adjacency constraints for Australia."""
    variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
    colors = ["Red", "Green", "Blue"]
    domains = {region: list(colors) for region in variables}
    neighbors: Adjacency = {
        "WA": ["NT", "SA"],
        "NT": ["WA", "SA", "Q"],
        "SA": ["WA", "NT", "Q", "NSW", "V"],
        "Q": ["NT", "SA", "NSW"],
        "NSW": ["Q", "SA", "V"],
        "V": ["SA", "NSW"],
        "T": [],
    }
    return variables, domains, neighbors


def main() -> None:
    """Solve and display the Australia Map Coloring CSP."""
    print("=== Practical 6a: CSP Map Coloring ===")
    variables, domains, neighbors = get_australia_map()

    solution = backtrack_map_coloring(variables, domains, neighbors, use_mrv=True)
    if solution is None:
        print("No valid coloring exists with the given domains.")
        return

    print("Valid Map Coloring Assignment (with MRV):")
    for region in variables:
        print(f"  {region:<4} -> {solution[region]}")

    # Verify all constraints
    all_valid = all(
        solution[r] != solution[n]
        for r in variables
        for n in neighbors[r]
    )
    print(f"\nConstraint Check Passed: {all_valid}")


if __name__ == "__main__":
    main()
