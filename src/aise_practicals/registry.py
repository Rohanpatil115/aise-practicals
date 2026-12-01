"""Registry and resource loader for AISE laboratory practicals."""

from __future__ import annotations

from dataclasses import dataclass
from importlib import resources
from typing import Dict, List, Optional, Tuple


@dataclass(frozen=True)
class Practical:
    """Metadata describing a single AISE laboratory practical."""

    id: str
    title: str
    short_description: str
    filename: str
    objective: str
    algorithm: str
    time_complexity: str
    space_complexity: str
    dependencies: str
    sample_io: str
    aliases: Tuple[str, ...]
    keywords: Tuple[str, ...]


PRACTICALS: Tuple[Practical, ...] = (
    Practical(
        id="1",
        title="Intelligent Agent (Vacuum Cleaner)",
        short_description="Simple reflex Vacuum Cleaner agent in a two-room environment.",
        filename="practical_01_vacuum.py",
        objective=(
            "Implement a simple reflex Vacuum Cleaner agent operating in a "
            "two-room (A and B) environment using condition-action rules."
        ),
        algorithm="Simple Reflex Agent (Percept -> Condition-Action Rule -> Action)",
        time_complexity="O(T) where T is the number of simulation steps",
        space_complexity="O(1) (no internal history stored)",
        dependencies="Python standard library only",
        sample_io=(
            "Input: Room A=Dirty, Room B=Dirty, Start=A | "
            "Output: Suck -> Right -> Suck -> All rooms Clean"
        ),
        aliases=("01", "vacuum", "agent", "reflex"),
        keywords=("peas", "simple reflex", "intelligent agent", "vacuum", "rooms"),
    ),
    Practical(
        id="2a",
        title="Breadth-First Search (BFS)",
        short_description="Level-order graph traversal using collections.deque.",
        filename="practical_02a_bfs.py",
        objective=(
            "Traverse an unweighted graph level by level starting from a given "
            "vertex while handling cycles using a visited set."
        ),
        algorithm="Breadth-First Search (FIFO Queue via collections.deque)",
        time_complexity="O(V + E)",
        space_complexity="O(V)",
        dependencies="Python standard library only (collections.deque)",
        sample_io="Input: Start='A' on sample graph | Output: A -> B -> C -> D -> E -> F",
        aliases=("02a", "bfs", "breadth-first"),
        keywords=("graph", "traversal", "queue", "deque", "unweighted", "cycles"),
    ),
    Practical(
        id="2b",
        title="Depth-First Search (DFS)",
        short_description="Depth-first graph traversal using recursion and stack.",
        filename="practical_02b_dfs.py",
        objective=(
            "Explore a graph as deeply as possible along each branch before "
            "backtracking, handling cycles safely."
        ),
        algorithm="Depth-First Search (Recursive Call Stack / Explicit Stack)",
        time_complexity="O(V + E)",
        space_complexity="O(V)",
        dependencies="Python standard library only",
        sample_io="Input: Start='A' on sample graph | Output: A -> B -> D -> E -> F -> C",
        aliases=("02b", "dfs", "depth-first"),
        keywords=("graph", "traversal", "stack", "recursion", "cycles"),
    ),
    Practical(
        id="3",
        title="Uniform Cost Search (UCS)",
        short_description="Least-cost path search in a weighted graph using heapq.",
        filename="practical_03_ucs.py",
        objective=(
            "Find the minimum-cost path between source and destination in a "
            "non-negative weighted graph using a priority queue."
        ),
        algorithm="Uniform Cost Search (Dijkstra-like Best-First by path cost g(n))",
        time_complexity="O((V + E) log V)",
        space_complexity="O(V)",
        dependencies="Python standard library only (heapq)",
        sample_io="Input: Source='A', Goal='G' | Output: Path A -> C -> F -> G, Cost = 7",
        aliases=("03", "ucs", "uniform-cost"),
        keywords=("weighted graph", "priority queue", "heapq", "shortest path", "cost"),
    ),
    Practical(
        id="4a",
        title="Greedy Best-First Search",
        short_description="Heuristic-driven graph search ordered solely by h(n).",
        filename="practical_04a_greedy.py",
        objective=(
            "Demonstrate informed search that expands nodes with the lowest "
            "heuristic estimate h(n), and show why optimality is not guaranteed."
        ),
        algorithm="Greedy Best-First Search (Priority Queue ordered by h(n))",
        time_complexity="O(b^m) worst-case (or O((V + E) log V) on finite graphs)",
        space_complexity="O(V)",
        dependencies="Python standard library only (heapq)",
        sample_io="Input: Start='S', Goal='G' | Output: Visited order, path, and path cost",
        aliases=("04a", "greedy", "gbfs", "best-first"),
        keywords=("heuristic", "informed search", "greedy", "suboptimal", "heapq"),
    ),
    Practical(
        id="4b",
        title="A* Search",
        short_description="Optimal informed search using f(n) = g(n) + h(n).",
        filename="practical_04b_astar.py",
        objective=(
            "Find an optimal path from start to goal using f(n) = g(n) + h(n) "
            "with an admissible and consistent heuristic."
        ),
        algorithm="A* Search (Priority Queue ordered by f(n) = g(n) + h(n))",
        time_complexity="O(E log V) with consistent heuristic (exponential worst case)",
        space_complexity="O(V)",
        dependencies="Python standard library only (heapq)",
        sample_io="Input: Start='S', Goal='G' | Output: Optimal path and minimum cost",
        aliases=("04b", "astar", "a*", "a-star"),
        keywords=("heuristic", "admissible", "consistent", "optimal", "f=g+h"),
    ),
    Practical(
        id="5a",
        title="Hill Climbing: 8-Queens",
        short_description="Local search for 8-Queens with bounded random restarts.",
        filename="practical_05a_queens.py",
        objective=(
            "Solve the 8-Queens problem using steepest-ascent Hill Climbing and "
            "bounded random restarts to escape local optima."
        ),
        algorithm="Steepest-Ascent Hill Climbing with Random Restarts",
        time_complexity="O(R * S * N^2) bounded by max restarts R and steps S (N=8)",
        space_complexity="O(N) for the 1D board representation",
        dependencies="Python standard library only (random)",
        sample_io="Output: Final 8-Queens board with heuristic h = 0 attacking pairs",
        aliases=("05a", "queens", "8queens", "8-queens"),
        keywords=("hill climbing", "local search", "local optima", "random restart"),
    ),
    Practical(
        id="5b",
        title="Hill Climbing: 8-Puzzle",
        short_description="3x3 sliding puzzle solver using Manhattan distance.",
        filename="practical_05b_puzzle.py",
        objective=(
            "Solve the 8-Puzzle using Hill Climbing with Manhattan distance, "
            "solvability checking via inversions, and local-optima detection."
        ),
        algorithm="Hill Climbing (Manhattan Distance Heuristic + Inversion Check)",
        time_complexity="O(S * b) where S is bounded steps and b <= 4 neighbors",
        space_complexity="O(1) (fixed 3x3 board)",
        dependencies="Python standard library only",
        sample_io="Input: 3x3 start board | Output: Intermediate states and Solved/Stuck status",
        aliases=("05b", "puzzle", "8puzzle", "8-puzzle"),
        keywords=("hill climbing", "manhattan", "inversions", "solvability", "local optima"),
    ),
    Practical(
        id="6a",
        title="CSP: Map Coloring",
        short_description="Backtracking CSP solver for map coloring with optional MRV.",
        filename="practical_06a_map.py",
        objective=(
            "Assign colors to map regions so no adjacent regions share a color "
            "using recursive backtracking and Minimum Remaining Values (MRV)."
        ),
        algorithm="Backtracking CSP with Constraint Checking and optional MRV",
        time_complexity="O(d^n) worst-case (d = colors, n = regions)",
        space_complexity="O(n) recursion depth and assignment map",
        dependencies="Python standard library only",
        sample_io="Output: Valid color assignment for all Australia regions",
        aliases=("06a", "map", "coloring", "map-coloring"),
        keywords=("csp", "backtracking", "mrv", "constraints", "domains", "variables"),
    ),
    Practical(
        id="6b",
        title="CSP: 9x9 Sudoku Solver",
        short_description="Backtracking CSP solver for 9x9 Sudoku puzzles.",
        filename="practical_06b_sudoku.py",
        objective=(
            "Solve a 9x9 Sudoku puzzle using recursive backtracking while validating "
            "row, column, and 3x3 subgrid constraints."
        ),
        algorithm="Backtracking CSP (Row, Column, and 3x3 Box Constraints)",
        time_complexity="O(9^k) worst-case where k is the number of empty cells",
        space_complexity="O(k) recursion stack",
        dependencies="Python standard library only",
        sample_io="Input: 9x9 grid with 0s | Output: Initial and solved 9x9 Sudoku boards",
        aliases=("06b", "sudoku", "csp-sudoku"),
        keywords=("csp", "sudoku", "backtracking", "constraints", "9x9"),
    ),
    Practical(
        id="7",
        title="AI Requirements & Documentation Generator",
        short_description="Generate SRS, user stories, and docs via Gemini/OpenAI or offline demo.",
        filename="practical_07_srs.py",
        objective=(
            "Generate a Software Requirements Specification (SRS), functional/non-functional "
            "requirements, user stories, acceptance criteria, and docs using an AI API or offline demo."
        ),
        algorithm="Prompt-Engineered LLM Generation (with Offline Demonstration Fallback)",
        time_complexity="O(1) API call / O(N) output length",
        space_complexity="O(N) generated text",
        dependencies="Optional: google-genai>=2.30.1 or openai>=1.0.0 (offline mode built-in)",
        sample_io="Input: Project description | Output: Structured SRS & user stories",
        aliases=("07", "srs", "requirements", "docs"),
        keywords=("gemini", "openai", "srs", "user stories", "documentation", "ai"),
    ),
    Practical(
        id="8",
        title="AI Code Generation & Code Review",
        short_description="Generate Python code and review existing code for bugs and complexity.",
        filename="practical_08_code_review.py",
        objective=(
            "Generate Python code from a specification and review existing code for "
            "bugs, improvements, and time complexity without executing generated code."
        ),
        algorithm="LLM Code Synthesis & Static Review Prompting (with Offline Demo)",
        time_complexity="O(1) API call / O(N) response length",
        space_complexity="O(N) code and review text",
        dependencies="Optional: google-genai>=2.30.1 or openai>=1.0.0 (offline mode built-in)",
        sample_io="Input: Requirement or Python snippet | Output: Generated code / Bug review",
        aliases=("08", "review", "codereview", "code-review", "codegen"),
        keywords=("gemini", "openai", "code generation", "code review", "complexity", "bugs"),
    ),
    Practical(
        id="9",
        title="AI Unit Test Generation & Bug Detection",
        short_description="Generate pytest/unittest cases and detect logical bugs safely.",
        filename="practical_09_testing.py",
        objective=(
            "Analyze Python source code to generate unit tests, identify logical bugs "
            "and edge cases, and suggest fixes without executing untrusted code."
        ),
        algorithm="LLM Test Synthesis & Bug Analysis (with Offline Demo)",
        time_complexity="O(1) API call / O(N) test suite size",
        space_complexity="O(N) generated test code",
        dependencies="Optional: google-genai>=2.30.1 or openai>=1.0.0 (offline mode built-in)",
        sample_io="Input: Python function | Output: Logical bugs, edge cases, unittest suite",
        aliases=("09", "testing", "tests", "unittest", "pytest", "bug-detection"),
        keywords=("gemini", "openai", "unit test", "pytest", "unittest", "edge cases"),
    ),
    Practical(
        id="10",
        title="Streamlit AI Software Engineering Assistant",
        short_description="4-module Streamlit web app for AI-assisted software engineering.",
        filename="practical_10_streamlit.py",
        objective=(
            "Provide an interactive Streamlit dashboard with Requirement Analyzer, "
            "Code Generator & Reviewer, Documentation Generator, and Test Case Generator."
        ),
        algorithm="Interactive Streamlit UI + LLM Client / Offline Demo Mode",
        time_complexity="Interactive (event-driven per user request)",
        space_complexity="O(N) session output",
        dependencies="Optional: streamlit>=1.30.0, google-genai>=2.30.1 or openai>=1.0.0",
        sample_io="Run: streamlit run practical_10_streamlit.py | Output: 4-module web UI",
        aliases=("10", "streamlit", "app", "assistant"),
        keywords=("streamlit", "web ui", "srs", "code review", "documentation", "testing"),
    ),
)

PRACTICAL_GROUPS: Dict[str, Tuple[str, ...]] = {
    "2": ("2a", "2b"),
    "4": ("4a", "4b"),
    "5": ("5a", "5b"),
    "6": ("6a", "6b"),
}

_BY_ID: Dict[str, Practical] = {p.id.lower(): p for p in PRACTICALS}
_BY_ALIAS: Dict[str, Practical] = {}
for _p in PRACTICALS:
    for _alias in _p.aliases:
        _BY_ALIAS[_alias.lower()] = _p


def list_practicals() -> List[Practical]:
    """Return all registered practicals in syllabus order."""
    return list(PRACTICALS)


def get_practical(identifier: str) -> Optional[Practical]:
    """Resolve a practical by exact ID (case-insensitive) or alias."""
    key = identifier.strip().lower()
    if key in _BY_ID:
        return _BY_ID[key]
    return _BY_ALIAS.get(key)


def get_variants_for_group(identifier: str) -> List[Practical]:
    """Return variant practicals if identifier is a parent group (e.g., '2')."""
    key = identifier.strip().lower().lstrip("0") or identifier.strip().lower()
    variant_ids = PRACTICAL_GROUPS.get(key)
    if not variant_ids:
        return []
    return [_BY_ID[vid] for vid in variant_ids if vid in _BY_ID]


def search_practicals(query: str) -> List[Practical]:
    """Search practicals by ID, title, description, algorithm, alias, or keyword."""
    term = query.strip().lower()
    if not term:
        return list_practicals()
    matches: List[Practical] = []
    for p in PRACTICALS:
        haystack = " ".join(
            [
                p.id,
                p.title,
                p.short_description,
                p.objective,
                p.algorithm,
                " ".join(p.aliases),
                " ".join(p.keywords),
            ]
        ).lower()
        if term in haystack:
            matches.append(p)
    return matches


def get_practical_source(practical: Practical) -> str:
    """Read the complete UTF-8 source code of a bundled practical."""
    resource_file = resources.files("aise_practicals.resources").joinpath(
        practical.filename
    )
    return resource_file.read_text(encoding="utf-8")


def read_note_text(filename: str) -> str:
    """Read a bundled Markdown note file in UTF-8."""
    note_file = resources.files("aise_practicals.notes").joinpath(filename)
    return note_file.read_text(encoding="utf-8")
