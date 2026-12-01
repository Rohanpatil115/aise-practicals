"""
Practical 5b: Hill Climbing using 8-Puzzle.

Algorithm Explanation:
----------------------
The 8-Puzzle consists of a 3x3 grid with tiles numbered 1..8 and one blank (0).
We use Steepest-Ascent Hill Climbing with the Manhattan Distance heuristic:
    h(state) = sum over tiles 1..8 of (|row - goal_row| + |col - goal_col|)

Solvability Validation:
A 3x3 8-Puzzle state is solvable (with respect to the standard goal
[[1,2,3],[4,5,6],[7,8,0]]) if and only if the number of inversions in the
flattened tile sequence (ignoring 0) is EVEN.

Local Optima Handling:
Hill Climbing only moves to a strictly better neighbor (lower Manhattan
distance). If no neighbor improves h(state), it stops and clearly reports
that it reached a local optimum rather than looping infinitely.

Complexity:
- Time Complexity : O(S * b), where S <= max_steps and branching factor b <= 4.
- Space Complexity: O(1) (fixed 3x3 grid).

Sample Input & Expected Output:
-------------------------------
Start State (solvable, 3 steps from goal):
    1 2 3
    4 0 5
    7 8 6
Expected Output:
    Solvable: True
    Step 0 (h=2) -> Step 1 (h=1) -> Step 2 (h=0)
    Status: SOLVED! Goal state reached.
"""

from typing import List, Tuple


Board = Tuple[Tuple[int, ...], ...]

GOAL_BOARD: Board = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0),
)

GOAL_POSITIONS = {
    GOAL_BOARD[r][c]: (r, c)
    for r in range(3)
    for c in range(3)
}


def validate_board(board: Board) -> None:
    """Validate that the board is 3x3 and contains digits 0..8 exactly once."""
    if len(board) != 3 or any(len(row) != 3 for row in board):
        raise ValueError("Board must be a 3x3 grid.")
    flat = [cell for row in board for cell in row]
    if sorted(flat) != list(range(9)):
        raise ValueError("Board must contain each number from 0 to 8 exactly once.")


def is_solvable(board: Board) -> bool:
    """Return True if the 3x3 8-puzzle board has an even number of inversions."""
    validate_board(board)
    tiles = [cell for row in board for cell in row if cell != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions % 2 == 0


def manhattan_distance(board: Board) -> int:
    """Compute the sum of Manhattan distances of tiles 1..8 from their goal positions."""
    distance = 0
    for r in range(3):
        for c in range(3):
            tile = board[r][c]
            if tile != 0:
                goal_r, goal_c = GOAL_POSITIONS[tile]
                distance += abs(r - goal_r) + abs(c - goal_c)
    return distance


def get_neighbors(board: Board) -> List[Board]:
    """Generate all valid boards reachable by sliding one tile into the blank (0)."""
    blank_r, blank_c = next(
        (r, c) for r in range(3) for c in range(3) if board[r][c] == 0
    )
    neighbors: List[Board] = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = blank_r + dr, blank_c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            grid = [list(row) for row in board]
            grid[blank_r][blank_c], grid[nr][nc] = grid[nr][nc], grid[blank_r][blank_c]
            neighbors.append(tuple(tuple(row) for row in grid))
    return neighbors


def hill_climbing_8_puzzle(
    start: Board,
    max_steps: int = 50,
) -> Tuple[bool, List[Tuple[Board, int]], str]:
    """
    Attempt to solve the 8-Puzzle using Steepest-Ascent Hill Climbing.

    Returns:
        (solved, trace_of_states_and_h, status_message)
    """
    if not is_solvable(start):
        return False, [(start, manhattan_distance(start))], "UNSOLVABLE: Odd inversion count."

    current = start
    current_h = manhattan_distance(current)
    trace: List[Tuple[Board, int]] = [(current, current_h)]

    for _ in range(max_steps):
        if current == GOAL_BOARD:
            return True, trace, "SOLVED: Goal state reached."

        best_neighbor = current
        best_h = current_h
        for neighbor in get_neighbors(current):
            h = manhattan_distance(neighbor)
            if h < best_h:
                best_h = h
                best_neighbor = neighbor

        if best_h >= current_h:
            return (
                False,
                trace,
                f"FAILED (Local Optimum): No neighbor improves Manhattan distance h={current_h}.",
            )

        current, current_h = best_neighbor, best_h
        trace.append((current, current_h))

    if current == GOAL_BOARD:
        return True, trace, "SOLVED: Goal state reached."
    return False, trace, f"FAILED: Step limit ({max_steps}) reached before goal."


def format_board(board: Board) -> str:
    """Return a clean 3x3 string representation of the board."""
    return "\n".join(" ".join(str(x) for x in row) for row in board)


def main() -> None:
    """Demonstrate 8-Puzzle Hill Climbing on a solvable board."""
    print("=== Practical 5b: Hill Climbing for 8-Puzzle ===")
    start_board: Board = (
        (1, 2, 3),
        (4, 0, 5),
        (7, 8, 6),
    )

    try:
        solved, trace, status = hill_climbing_8_puzzle(start_board)
        for step_idx, (state, h) in enumerate(trace):
            print(f"\nStep {step_idx} (Manhattan h = {h}):")
            print(format_board(state))

        print("\nResult:", "SUCCESS" if solved else "FAILED")
        print("Details:", status)
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
