"""Tests for the junk-file finder."""
import sys
from pathlib import Path

# El módulo vive en la raíz del repo, no en un paquete instalable
sys.path.insert(0, str(Path(__file__).parent.parent))

from cleaner import find_junk  # noqa: E402


def _touch(path: Path, size: int = 10) -> None:
    """Create a small file with dummy content."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x" * size)


def test_detects_junk_files(tmp_path: Path) -> None:
    """Junk patterns anywhere in the tree must be found."""
    _touch(tmp_path / "app.log")
    _touch(tmp_path / "build" / "cache.tmp")
    _touch(tmp_path / "deep" / "nested" / "Thumbs.db")

    junk = find_junk(tmp_path)
    names = {p.name for p in junk}

    assert names == {"app.log", "cache.tmp", "Thumbs.db"}


def test_ignores_regular_files(tmp_path: Path) -> None:
    """Normal source/data files must never be flagged as junk."""
    _touch(tmp_path / "main.py")
    _touch(tmp_path / "data.csv")
    _touch(tmp_path / "notes.txt")

    assert find_junk(tmp_path) == []


def test_empty_folder(tmp_path: Path) -> None:
    """An empty folder yields no junk and no errors."""
    assert find_junk(tmp_path) == []
