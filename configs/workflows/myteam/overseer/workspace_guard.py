"""On-disk workspace snapshots that detect and revert unapproved edits.

The overseer keeps one approved copy of the workspace. Only worker sessions
move it forward, so any other difference was made by the overseer.
"""

from __future__ import annotations

import filecmp
import shutil
from collections.abc import Iterator
from pathlib import Path

# Environment and cache directories are left alone so the overseer can
# install dependencies and run checks.

IGNORED_DIRS = frozenset(
    {
        ".venv",
        "venv",
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "node_modules",
        ".git",
    }
)


def capture(root: Path, snapshot: Path) -> None:
    """Replace the snapshot with a copy of the workspace."""
    if snapshot.exists():
        shutil.rmtree(snapshot)
    snapshot.mkdir(parents=True)
    for path in _walk(root):
        target = snapshot / path.relative_to(root)
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            shutil.copy2(path, target)


def changed_files(root: Path, snapshot: Path) -> list[str]:
    """List files added, removed, or modified since the snapshot."""
    current = _files(root)
    saved = _files(snapshot)
    return sorted(
        rel
        for rel in current.keys() | saved.keys()
        if rel not in current
        or rel not in saved
        or not filecmp.cmp(current[rel], saved[rel], shallow=False)
    )


def restore(root: Path, snapshot: Path) -> list[str]:
    """Undo every change since the snapshot and return the touched files."""
    touched = changed_files(root, snapshot)
    for rel in touched:
        source = snapshot / rel
        target = root / rel
        if source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        else:
            target.unlink(missing_ok=True)
    saved_dirs = _dirs(snapshot)
    for rel in sorted(_dirs(root) - saved_dirs, reverse=True):
        path = root / rel
        if not any(path.iterdir()):
            path.rmdir()
    for rel in saved_dirs:
        (root / rel).mkdir(parents=True, exist_ok=True)
    return touched


def _walk(root: Path) -> Iterator[Path]:
    """Yield files and directories under root outside the ignored dirs."""
    if not root.is_dir():
        return
    for path in sorted(root.iterdir()):
        if path.is_symlink():
            continue
        if path.is_dir():
            if path.name in IGNORED_DIRS:
                continue
            yield path
            yield from _walk(path)
        elif path.is_file():
            yield path


def _files(root: Path) -> dict[str, Path]:
    return {
        path.relative_to(root).as_posix(): path
        for path in _walk(root)
        if path.is_file()
    }


def _dirs(root: Path) -> set[str]:
    return {
        path.relative_to(root).as_posix()
        for path in _walk(root)
        if path.is_dir()
    }
