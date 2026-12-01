"""Tests for bundled practical source files (syntax, structure, no secrets)."""

import ast
import re

from aise_practicals.registry import PRACTICALS, get_practical_source


def test_all_practicals_valid_python_syntax():
    for p in PRACTICALS:
        source = get_practical_source(p)
        tree = ast.parse(source, filename=p.filename)
        assert isinstance(tree, ast.Module)


def test_all_practicals_standalone_and_no_internal_imports():
    for p in PRACTICALS:
        source = get_practical_source(p)
        assert "aise_practicals" not in source, (
            f"{p.filename} must be standalone and not import aise_practicals"
        )
        assert "def main(" in source, f"{p.filename} should define main()"
        assert 'if __name__ == "__main__":' in source


def test_no_hardcoded_secrets_or_api_keys():
    secret_patterns = [
        re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
        re.compile(r"sk-[0-9A-Za-z]{20,}"),
    ]
    for p in PRACTICALS:
        source = get_practical_source(p)
        for pattern in secret_patterns:
            assert not pattern.search(source), f"Potential secret found in {p.filename}"
