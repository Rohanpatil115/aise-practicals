"""
Practical 5a: Hill Climbing using 8-Queens.

Algorithm Explanation:
----------------------
The 8-Queens problem places 8 queens on an 8x8 chessboard so that no two
queens attack each other (same row, column, or diagonal).

State Representation:
A simple 1D Python list `board` of length 8, where `board[col] = row`
(0-indexed). This guarantees one queen per column.

Heuristic Function h(board):
Number of pairs of attacking queens (same row or same diagonal). Goal: h = 0.

Local Optima & Random Restarts:
Steepest-Ascent Hill Climbing always moves to the neighbor with the lowest
heuristic value. When no neighbor improves h(board), the search has reached
a local optimum (or plateau). Bounded random restarts reset the board to a
new random state up to `max_restarts` times to avoid infinite loops.

Complexity:
- Time Complexity : O(R * S * N^2), bounded by max_restarts R, max_steps S, N=8.
- Space Complexity: O(N) for the 1D board list.

Sample Output:
--------------
Solved in 2 restart(s)!
Final Board (col -> row): [0, 4, 7, 5, 2, 6, 1, 3]
Attacking Queen Pairs (h): 0
"""

import random
from typing import List, Optional, Tuple


BOARD_SIZE = 8


def count_attacking_pairs(board: List[int]) -> int:
    """Count the number of pairs of queens attacking each other."""
    attacks = 0
    n = len(board)
    for c1 in range(n):
        for c2 in range(c1 + 1, n):
            same_row = board[c1] == board[c2]
            same_diag = abs(board[c1] - board[c2]) == abs(c1 - c2)
            if same_row or same_diag:
                attacks += 1
    return attacks


def get_best_neighbor(board: List[int]) -> Tuple[List[int], int]:
    """Generate all single-queen column moves and return the best neighbor."""
    n = len(board)
    best_board = list(board)
    best_h = count_attacking_pairs(board)

    for col in range(n):
        original_row = board[col]
        for row in range(n):
            if row == original_row:
                continue
            candidate = list(board)
            candidate[col] = row
            h = count_attacking_pairs(candidate)
            if h < best_h:
                best_h = h
                best_board = candidate

    return best_board, best_h


def hill_climbing_8_queens(
    max_restarts: int = 100,
    max_steps_per_restart: int = 100,
    seed: Optional[int] = None,
) -> Tuple[List[int], int, int]:
    """
    Solve 8-Queens using Hill Climbing with bounded random restarts.

    Returns:
        (final_board, final_h, restarts_used)
    """
    rng = random.Random(seed)
    best_overall_board: List[int] = []
    best_overall_h = float("inf")

    for restart in range(1, max_restarts + 1):
        current = [rng.randrange(BOARD_SIZE) for _ in range(BOARD_SIZE)]
        current_h = count_attacking_pairs(current)

        for _ in range(max_steps_per_restart):
            if current_h == 0:
                return current, 0, restart

            neighbor, neighbor_h = get_best_neighbor(current)
            if neighbor_h >= current_h:
                # Reached a local optimum; stop this restart
                break
            current, current_h = neighbor, neighbor_h

        if current_h < best_overall_h:
            best_overall_h = current_h
            best_overall_board = current

        if current_h == 0:
            return current, 0, restart

    return best_overall_board, int(best_overall_h), max_restarts


def format_board(board: List[int]) -> str:
    """Format an 8-Queens board as a readable 8x8 ASCII grid."""
    lines: List[str] = []
    for row in range(len(board)):
        cells = ["Q" if board[col] == row else "." for col in range(len(board))]
        lines.append(" ".join(cells))
    return "\n".join(lines)


def main() -> None:
    """Run Hill Climbing for the 8-Queens problem."""
    print("=== Practical 5a: Hill Climbing for 8-Queens ===")
    board, h, restarts = hill_climbing_8_queens(max_restarts=100, seed=42)

    if h == 0:
        print(f"Solution found in {restarts} attempt(s)!")
    else:
        print(f"Stopped after {restarts} restarts at best local optimum (h={h}).")

    print("Final Board (col -> row):", board)
    print("Attacking Queen Pairs (h):", h)
    print("\nChessboard Layout:")
    print(format_board(board))


if __name__ == "__main__":
    main()
