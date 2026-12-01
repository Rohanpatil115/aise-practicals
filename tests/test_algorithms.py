"""Functional tests for practical algorithms and mocked AI practicals."""

import sys
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from aise_practicals.resources import (
    practical_01_vacuum,
    practical_02a_bfs,
    practical_02b_dfs,
    practical_03_ucs,
    practical_04a_greedy,
    practical_04b_astar,
    practical_05a_queens,
    practical_05b_puzzle,
    practical_06a_map,
    practical_06b_sudoku,
    practical_07_srs,
    practical_08_code_review,
    practical_09_testing,
    practical_10_streamlit,
)


def test_practical_01_vacuum():
    rooms, loc, actions = practical_01_vacuum.run_vacuum_simulation(
        {"A": "Dirty", "B": "Dirty"}, "A"
    )
    assert rooms == {"A": "Clean", "B": "Clean"}
    assert loc == "B"
    assert len(actions) == 3


def test_practical_02a_bfs_traversal_with_cycle():
    graph = practical_02a_bfs.get_sample_graph()
    order = practical_02a_bfs.bfs(graph, "A")
    assert order == ["A", "B", "C", "D", "E", "F"]


def test_practical_02b_dfs_traversal_with_cycle():
    graph = practical_02b_dfs.get_sample_graph()
    order = practical_02b_dfs.dfs_recursive(graph, "A")
    assert order[0] == "A"
    assert set(order) == set(graph.keys())
    assert len(order) == len(graph)


def test_practical_03_ucs_cost_and_negative_rejection():
    graph = practical_03_ucs.get_sample_graph()
    path, cost = practical_03_ucs.uniform_cost_search(graph, "A", "G")
    assert path == ["A", "C", "E", "G"]
    assert cost == 7.0

    # Unreachable destination
    graph_unreach = {"A": [("B", 1)], "B": [], "Z": []}
    p_none, c_inf = practical_03_ucs.uniform_cost_search(graph_unreach, "A", "Z")
    assert p_none is None
    assert c_inf == float("inf")

    # Negative edge weight rejection
    bad_graph = {"A": [("B", -2)], "B": []}
    with pytest.raises(ValueError):
        practical_03_ucs.uniform_cost_search(bad_graph, "A", "B")


def test_practical_04a_greedy_and_04b_astar():
    g_graph, g_h = practical_04a_greedy.get_sample_problem()
    visited, g_path, g_cost = practical_04a_greedy.greedy_best_first_search(
        g_graph, g_h, "S", "G"
    )
    assert visited == ["S", "B", "G"]
    assert g_path == ["S", "B", "G"]
    assert g_cost == 11.0  # Demonstrates suboptimal greedy choice

    a_graph, a_h = practical_04b_astar.get_sample_problem()
    a_path, a_cost = practical_04b_astar.astar_search(a_graph, a_h, "S", "G")
    assert a_path == ["S", "A", "B", "C", "G"]
    assert a_cost == 8.0


def test_practical_05a_8_queens():
    board, h, _ = practical_05a_queens.hill_climbing_8_queens(max_restarts=100, seed=42)
    assert h == 0
    assert practical_05a_queens.count_attacking_pairs(board) == 0


def test_practical_05b_8_puzzle():
    solvable = (
        (1, 2, 3),
        (4, 0, 5),
        (7, 8, 6),
    )
    solved, trace, _ = practical_05b_puzzle.hill_climbing_8_puzzle(solvable)
    assert solved is True
    assert trace[-1][0] == practical_05b_puzzle.GOAL_BOARD

    unsolvable = (
        (1, 2, 3),
        (4, 5, 6),
        (8, 7, 0),
    )
    assert practical_05b_puzzle.is_solvable(unsolvable) is False
    solved_bad, _, msg = practical_05b_puzzle.hill_climbing_8_puzzle(unsolvable)
    assert solved_bad is False
    assert "UNSOLVABLE" in msg


def test_practical_06a_map_coloring():
    variables, domains, neighbors = practical_06a_map.get_australia_map()
    solution = practical_06a_map.backtrack_map_coloring(variables, domains, neighbors)
    assert solution is not None
    assert set(solution.keys()) == set(variables)
    for region in variables:
        for adj in neighbors[region]:
            assert solution[region] != solution[adj]


def test_practical_06b_sudoku_valid_and_invalid():
    puzzle = practical_06b_sudoku.get_sample_puzzle()
    assert practical_06b_sudoku.solve_sudoku(puzzle) is True

    # Verify rows, cols, and 3x3 boxes contain 1..9
    expected = set(range(1, 10))
    for r in range(9):
        assert set(puzzle[r]) == expected
    for c in range(9):
        assert {puzzle[r][c] for r in range(9)} == expected
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = {puzzle[br + dr][bc + dc] for dr in range(3) for dc in range(3)}
            assert box == expected

    # Invalid initial conflict
    bad = practical_06b_sudoku.get_sample_puzzle()
    bad[0][1] = 5  # conflicts with bad[0][0] == 5
    with pytest.raises(ValueError):
        practical_06b_sudoku.solve_sudoku(bad)


def test_ai_practicals_offline_and_missing_optional_deps(monkeypatch):
    # Ensure offline mode works with no network or API keys
    srs = practical_07_srs.generate_requirements_package("Quiz App", offline_demo=True)
    assert "Software Requirements Specification" in srs

    code = practical_08_code_review.generate_code("Sort numbers", offline_demo=True)
    assert "def " in code

    review = practical_08_code_review.review_code("def f(): pass", offline_demo=True)
    assert "Time & Space Complexity" in review

    tests_out = practical_09_testing.analyze_and_generate_tests("def f(): pass", offline_demo=True)
    assert "unittest" in tests_out

    st_demo = practical_10_streamlit.offline_demo_response(
        "AI Requirement Analyzer", "Library system"
    )
    assert "Functional Requirements" in st_demo

    # Simulate missing google-genai dependency with key set -> graceful fallback
    monkeypatch.setenv("GEMINI_API_KEY", "dummy-test-key")
    monkeypatch.delitem(sys.modules, "google", raising=False)
    monkeypatch.delitem(sys.modules, "google.genai", raising=False)
    fallback_srs = practical_07_srs.generate_requirements_package(
        "Quiz App", offline_demo=False, provider="gemini"
    )
    assert "OFFLINE DEMONSTRATION MODE" in fallback_srs


def test_ai_practicals_mocked_gemini_response(monkeypatch):
    mock_client = MagicMock()
    mock_client.interactions.create.return_value = SimpleNamespace(
        output_text="MOCKED GEMINI OUTPUT"
    )
    mock_genai = MagicMock()
    mock_genai.Client.return_value = mock_client
    mock_google = SimpleNamespace(genai=mock_genai)

    monkeypatch.setenv("GEMINI_API_KEY", "dummy-test-key")
    monkeypatch.setitem(sys.modules, "google", mock_google)
    monkeypatch.setitem(sys.modules, "google.genai", mock_genai)

    out7 = practical_07_srs.generate_requirements_package("Inventory App", offline_demo=False)
    assert out7 == "MOCKED GEMINI OUTPUT"

    out8 = practical_08_code_review.review_code("x = 1", offline_demo=False)
    assert out8 == "MOCKED GEMINI OUTPUT"

    out9 = practical_09_testing.analyze_and_generate_tests("def add(a,b): return a+b", offline_demo=False)
    assert out9 == "MOCKED GEMINI OUTPUT"
