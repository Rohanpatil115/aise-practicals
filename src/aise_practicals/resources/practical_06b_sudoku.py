"""
Practical 6b: Constraint Satisfaction Problem (CSP) — 9x9 Sudoku Solver.

CSP Formulation:
----------------
- Variables: 81 cells (row, col) in a 9x9 grid (0 represents an empty cell).
- Domains  : Digits {1..9} for each empty cell.
- Constraints:
    1. All digits in each row must be unique.
    2. All digits in each column must be unique.
    3. All digits in each 3x3 subgrid must be unique.

Algorithm Explanation:
----------------------
Recursive Backtracking finds the next empty cell, tries digits 1..9 that
satisfy row, column, and 3x3 box constraints, and recurses. If no digit fits,
it resets the cell to 0 and backtracks. Initial boards are validated before
solving so invalid or conflicting puzzles are rejected cleanly.

Complexity:
- Time Complexity : O(9^k) worst-case, where k is the number of empty cells.
- Space Complexity: O(k) for the recursion call stack.

Sample Input & Expected Output:
-------------------------------
Initial 9x9 Sudoku with 0s for blanks -> Solved 9x9 Sudoku with all rows,
columns, and 3x3 boxes containing digits 1..9 exactly once.
"""

from typing import List, Optional, Tuple


Grid = List[List[int]]


def is_valid_move(grid: Grid, row: int, col: int, num: int) -> bool:
    """Check whether placing `num` at (row, col) satisfies Sudoku constraints."""
    if any(grid[row][c] == num for c in range(9)):
        return False
    if any(grid[r][col] == num for r in range(9)):
        return False

    box_row, box_col = (row // 3) * 3, (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == num:
                return False
    return True


def validate_initial_grid(grid: Grid) -> None:
    """Validate grid dimensions (9x9), value range (0..9), and initial consistency."""
    if len(grid) != 9 or any(len(row) != 9 for row in grid):
        raise ValueError("Sudoku grid must be exactly 9x9.")

    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            if not isinstance(val, int) or not (0 <= val <= 9):
                raise ValueError(f"Invalid value {val!r} at ({r}, {c}); expected 0..9.")
            if val != 0:
                grid[r][c] = 0
                ok = is_valid_move(grid, r, c, val)
                grid[r][c] = val
                if not ok:
                    raise ValueError(
                        f"Initial Sudoku board has a conflict at row {r + 1}, col {c + 1} (value {val})."
                    )


def find_empty_cell(grid: Grid) -> Optional[Tuple[int, int]]:
    """Return (row, col) of the next empty cell (0), or None if solved."""
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None


def solve_sudoku(grid: Grid) -> bool:
    """
    Solve a 9x9 Sudoku puzzle in-place using backtracking.

    Returns:
        True if a valid solution is found, False if unsolvable.
    """
    validate_initial_grid(grid)
    return _backtrack(grid)


def _backtrack(grid: Grid) -> bool:
    empty = find_empty_cell(grid)
    if empty is None:
        return True

    row, col = empty
    for num in range(1, 10):
        if is_valid_move(grid, row, col, num):
            grid[row][col] = num
            if _backtrack(grid):
                return True
            grid[row][col] = 0

    return False


def format_sudoku(grid: Grid) -> str:
    """Format a 9x9 Sudoku board with 3x3 box dividers."""
    lines: List[str] = []
    for r in range(9):
        if r % 3 == 0 and r != 0:
            lines.append("-" * 21)
        row_tokens = []
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row_tokens.append("|")
            row_tokens.append(str(grid[r][c]) if grid[r][c] != 0 else ".")
        lines.append(" ".join(row_tokens))
    return "\n".join(lines)


def get_sample_puzzle() -> Grid:
    """Return a standard solvable 9x9 Sudoku puzzle."""
    return [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]


def main() -> None:
    """Solve and display the sample 9x9 Sudoku puzzle."""
    print("=== Practical 6b: CSP 9x9 Sudoku Solver ===")
    puzzle = get_sample_puzzle()

    print("\nInitial Sudoku Board:")
    print(format_sudoku(puzzle))

    try:
        solved = solve_sudoku(puzzle)
        if solved:
            print("\nSolved Sudoku Board:")
            print(format_sudoku(puzzle))
        else:
            print("\nThis Sudoku puzzle is unsolvable.")
    except ValueError as exc:
        print(f"\nInvalid Puzzle: {exc}")


if __name__ == "__main__":
    main()
