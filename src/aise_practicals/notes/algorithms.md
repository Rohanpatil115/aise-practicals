# AISE Laboratory — Algorithm & Complexity Reference Notes

| ID | Topic | Data Structure / Technique | Time Complexity | Space Complexity | Optimal? |
|----|-------|----------------------------|-----------------|------------------|----------|
| `1` | Simple Reflex Vacuum Agent | Condition-Action Rules (PEAS) | O(T) | O(1) | Rational for observable 2-room world |
| `2a` | Breadth-First Search (BFS) | `collections.deque` (FIFO) + `visited` | O(V + E) | O(V) | Yes (unweighted shortest path) |
| `2b` | Depth-First Search (DFS) | Recursion / Stack + `visited` | O(V + E) | O(V) | No |
| `3` | Uniform Cost Search (UCS) | `heapq` min-heap ordered by `g(n)` | O((V + E) log V) | O(V) | Yes (non-negative weights) |
| `4a` | Greedy Best-First Search | `heapq` ordered by `h(n)` | O((V + E) log V) / O(b^m) | O(V) | No (ignores `g(n)`) |
| `4b` | A* Search | `heapq` ordered by `f(n) = g(n) + h(n)` | O(E log V) (consistent h) | O(V) | Yes (if `h` is admissible/consistent) |
| `5a` | Hill Climbing (8-Queens) | 1D list + attacking pairs + random restarts | O(R * S * N^2) | O(N) | Local search (not complete without restarts) |
| `5b` | Hill Climbing (8-Puzzle) | 3x3 grid + Manhattan distance + inversions | O(S * b) | O(1) | Local search (can stick at local optima) |
| `6a` | CSP Map Coloring | Backtracking + MRV heuristic | O(d^n) | O(n) | Complete |
| `6b` | CSP 9x9 Sudoku | Backtracking (row/col/3x3 box checks) | O(9^k) | O(k) | Complete |
| `7–10` | AI in Software Engineering | LLM Prompting (`google-genai` / `openai`) + Streamlit | O(1) API call | O(N) output | Human-in-the-loop review required |

## Key Formulas & Rules

1. **Evaluation Functions:**
   - **UCS:** `f(n) = g(n)`
   - **Greedy Best-First:** `f(n) = h(n)`
   - **A\*:** `f(n) = g(n) + h(n)`
2. **Admissible Heuristic:** `0 <= h(n) <= h*(n)` (never overestimates true remaining cost).
3. **Consistent (Monotone) Heuristic:** `h(n) <= c(n, n') + h(n')` for every edge `(n, n')`.
4. **8-Puzzle Solvability:** Flatten the 3x3 grid (excluding `0`); count inversions `(i < j and tile[i] > tile[j])`. Solvable iff inversion count is **even**.
5. **CSP Components:** Variables `X`, Domains `D`, Constraints `C`. **MRV (Minimum Remaining Values)** chooses the unassigned variable with the fewest legal values left.
