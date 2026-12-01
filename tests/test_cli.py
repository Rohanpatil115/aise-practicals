"""Tests for the `aise` CLI and `python -m aise_practicals` entrypoint."""

import subprocess
import sys

from aise_practicals import __version__
from aise_practicals.cli import main
from aise_practicals.registry import PRACTICALS, get_practical_source


def test_cli_list(capsys):
    code = main(["list"])
    assert code == 0
    out = capsys.readouterr().out
    for p in PRACTICALS:
        assert p.id in out
        assert p.title in out


def test_cli_show_every_practical(capsys):
    for p in PRACTICALS:
        code = main(["show", p.id])
        assert code == 0
        out = capsys.readouterr().out
        expected = get_practical_source(p)
        assert out.rstrip("\n") == expected.rstrip("\n")


def test_cli_show_group_and_aliases(capsys):
    assert main(["show", "2"]) == 0
    group_out = capsys.readouterr().out
    assert "2a" in group_out and "2b" in group_out

    assert main(["show", "bfs"]) == 0
    bfs_out = capsys.readouterr().out
    assert "Breadth-First Search" in bfs_out


def test_cli_invalid_id_no_traceback(capsys):
    code = main(["show", "does_not_exist"])
    assert code == 1
    captured = capsys.readouterr()
    assert "Error:" in captured.err
    assert "Traceback" not in captured.err


def test_cli_search_info_notes_viva(capsys):
    assert main(["search", "bfs"]) == 0
    assert "2a" in capsys.readouterr().out

    assert main(["info", "3"]) == 0
    info_out = capsys.readouterr().out
    assert "Uniform Cost Search" in info_out
    assert "O((V + E) log V)" in info_out

    assert main(["notes"]) == 0
    assert "Algorithm" in capsys.readouterr().out

    assert main(["viva"]) == 0
    assert "PEAS" in capsys.readouterr().out


def test_cli_version(capsys):
    try:
        main(["--version"])
    except SystemExit as exc:
        assert exc.code == 0
    assert __version__ in capsys.readouterr().out


def test_module_execution_from_different_working_directory(tmp_path):
    import os
    from pathlib import Path

    src_dir = str(Path(__file__).resolve().parents[1] / "src")
    env = os.environ.copy()
    existing_pp = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{src_dir}{os.pathsep}{existing_pp}" if existing_pp else src_dir

    proc = subprocess.run(
        [sys.executable, "-m", "aise_practicals", "show", "2a"],
        cwd=str(tmp_path),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0
    assert "collections" in proc.stdout
    assert "def bfs(" in proc.stdout
