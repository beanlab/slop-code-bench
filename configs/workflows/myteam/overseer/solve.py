"""
type: workflow
description: A read-only overseer directs worker sessions that write all the code.
usage: optional --max-delegations N; checkpoint inputs are supplied by the benchmark adapter
"""

from __future__ import annotations

import argparse
import json
import shutil
import tempfile
from pathlib import Path

from myteam.workflows import report_workflow_result
from overseer_state import locked_state
from overseer_state import state_dir
from scb_myteam import load_request
from scb_myteam import run_agent
from workspace_guard import capture
from workspace_guard import restore

HERE = Path(__file__).resolve().parent

# The overseer has no edit or write tool. Bash stays for checks, delegation,
# and `myteam result`; the workspace guard reverts any edits it makes.

OVERSEER_TOOLS = "read,grep,find,ls,bash"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-delegations", type=int, default=12)
    args = parser.parse_args()

    request = load_request()
    workspace = Path.cwd().resolve()
    snapshot_root = Path(tempfile.mkdtemp(prefix="scb-overseer-"))
    approved = snapshot_root / "approved"

    with locked_state(request) as state:
        capture(workspace, approved)
        state.update(
            workspace=str(workspace),
            approved_snapshot=str(approved),
            max_delegations=args.max_delegations,
            delegations=[],
            workers={},
        )

    try:
        result = run_agent(
            prompt=(HERE / "sol_prompt.md").read_text(encoding="utf-8"),
            input={
                "task": request["task"],
                "delegate": str(HERE / "delegate.py"),
                "max_delegations": args.max_delegations,
            },
            output={
                "status": "done if you would sign off on the code, otherwise incomplete.",
                "summary": "What was built, what you verified, and what remains.",
            },
            extra_args=["--tools", OVERSEER_TOOLS],
            label="sol",
        )
    finally:
        # Waits for any delegation still running, then drops the
        # overseer's own edits.

        with locked_state(request) as state:
            state["final_reverted"] = restore(workspace, approved)
            summary = {
                "delegations": len(state["delegations"]),
                "workers": sorted(state["workers"]),
                "final_reverted": state["final_reverted"],
            }
        shutil.rmtree(snapshot_root, ignore_errors=True)

    (state_dir(request) / "summary.json").write_text(
        json.dumps({**summary, "overseer": result.output}, indent=2),
        encoding="utf-8",
    )
    report_workflow_result(json.dumps({**summary, "overseer": result.output}))


if __name__ == "__main__":
    main()
