"""State shared by the overseer workflow and its delegate workflow.

Both workflows run in separate processes. They share a JSON state file in
the artifacts directory, guarded by one lock. A delegation holds the lock
for its whole run, so workers never share the workspace.
"""

from __future__ import annotations

import fcntl
import json
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

STATE_DIR = "overseer"


def state_dir(request: dict[str, Any]) -> Path:
    path = Path(request["artifacts_dir"]) / STATE_DIR
    path.mkdir(parents=True, exist_ok=True)
    return path


@contextmanager
def locked_state(request: dict[str, Any]) -> Iterator[dict[str, Any]]:
    """Hold the overseer lock and save the state on exit, even on error."""
    root = state_dir(request)
    state_path = root / "state.json"
    with (root / "state.lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        state: dict[str, Any] = (
            json.loads(state_path.read_text(encoding="utf-8"))
            if state_path.exists()
            else {}
        )
        try:
            yield state
        finally:
            state_path.write_text(
                json.dumps(state, indent=2, sort_keys=True), encoding="utf-8"
            )
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
