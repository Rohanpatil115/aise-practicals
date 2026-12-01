"""Tests for aise_practicals.registry."""

from aise_practicals.registry import (
    PRACTICALS,
    get_practical,
    get_practical_source,
    get_variants_for_group,
    list_practicals,
    read_note_text,
    search_practicals,
)


def test_list_practicals_count_and_ids():
    items = list_practicals()
    assert len(items) == 14
    ids = [p.id for p in items]
    assert ids == [
        "1", "2a", "2b", "3", "4a", "4b", "5a", "5b", "6a", "6b", "7", "8", "9", "10"
    ]


def test_aliases_resolve_correctly():
    expected = {
        "vacuum": "1",
        "bfs": "2a",
        "dfs": "2b",
        "ucs": "3",
        "greedy": "4a",
        "astar": "4b",
        "queens": "5a",
        "puzzle": "5b",
        "map": "6a",
        "sudoku": "6b",
        "srs": "7",
        "codereview": "8",
        "testing": "9",
        "streamlit": "10",
    }
    for alias, target_id in expected.items():
        p = get_practical(alias)
        assert p is not None, f"Alias {alias} failed to resolve"
        assert p.id == target_id


def test_invalid_practical_returns_none():
    assert get_practical("999") is None
    assert get_practical("nonexistent") is None


def test_group_variants():
    variants = get_variants_for_group("2")
    assert [v.id for v in variants] == ["2a", "2b"]
    assert get_variants_for_group("99") == []


def test_search_practicals():
    bfs_results = search_practicals("bfs")
    assert any(p.id == "2a" for p in bfs_results)

    csp_results = search_practicals("csp")
    assert {p.id for p in csp_results} >= {"6a", "6b"}

    assert search_practicals("zzzz_no_match") == []


def test_all_resources_and_notes_readable():
    for p in PRACTICALS:
        src = get_practical_source(p)
        assert len(src) > 100
        assert 'if __name__ == "__main__":' in src

    assert "Algorithm" in read_note_text("algorithms.md")
    assert "PEAS" in read_note_text("viva.md")
