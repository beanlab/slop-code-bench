"""
type: workflow
description: Run one worker session on a request from the overseer.
usage: myteam start delegate.py [--worker ID] "request text"
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from myteam.workflows import report_workflow_result
from overseer_state import locked_state
from scb_myteam import load_request
from scb_myteam import role_model
from scb_myteam import run_agent
from workspace_guard import capture
from workspace_guard import changed_files
from workspace_guard import restore

HERE = Path(__file__).resolve().parent
WORKER_ROLE = "worker"
FOLLOW_UP_PROMPT = (
    "Your lead has a follow-up request. Implement it in the workspace, run "
    "checks that show it works, and report honestly.\n\n"
    "## Request from your lead\n\n{{ request }}"
)
WORKER_OUTPUT = {
    "summary": "What you changed and why.",
    "checks": "The checks you ran and their results.",
    "open_issues": "Anything still failing or unfinished, or none.",
}


def main() -> None:
    parser = argparse.ArgumentParser(prog="delegate.py")
    parser.add_argument("--worker", help="Resume this earlier worker.")
    parser.add_argument("request", nargs="+", help="The work to do.")
    args = parser.parse_args()
    text = " ".join(args.request).strip()

    request = load_request()
    with locked_state(request) as state:
        report_workflow_result(json.dumps(_delegate(request, state, args.worker, text)))


def _delegate(
    request: dict[str, Any],
    state: dict[str, Any],
    worker_id: str | None,
    text: str,
) -> dict[str, Any]:
    if not state:
        return {"error": "No overseer session is active."}
    used = len(state["delegations"])
    remaining = state["max_delegations"] - used
    if remaining <= 0:
        return {"error": "No delegations remain. Review the code and finish."}
    if not text:
        return {"error": "The request is empty."}
    workers = state["workers"]
    if worker_id is not None and worker_id not in workers:
        return {"error": f"Unknown worker {worker_id!r}.", "workers": sorted(workers)}

    workspace = Path(state["workspace"])
    approved = Path(state["approved_snapshot"])
    os.chdir(workspace)
    reverted = restore(workspace, approved)

    if worker_id is None:
        worker_id = f"luna-{len(workers) + 1}"
        prompt = (HERE / "luna_prompt.md").read_text(encoding="utf-8")
        session_id = None
    else:
        prompt = FOLLOW_UP_PROMPT
        session_id = workers[worker_id]["session_id"]

    record: dict[str, Any] = {
        "worker": worker_id,
        "request": text,
        "reverted_overseer_edits": reverted,
    }
    state["delegations"].append(record)
    try:
        result = run_agent(
            prompt=prompt,
            input={"request": text, "task": request["task"]},
            output=WORKER_OUTPUT,
            model=role_model(request, WORKER_ROLE),
            session_id=session_id,
            label=worker_id,
        )
    finally:
        # The worker's edits become the approved state even when it fails,
        # so the guard never reverts worker code.

        record["changed_files"] = changed_files(workspace, approved)
        capture(workspace, approved)

    workers[worker_id] = {
        "session_id": result.session_id or session_id,
        "requests": workers.get(worker_id, {}).get("requests", 0) + 1,
    }
    output = result.output if isinstance(result.output, dict) else {"summary": result.output}
    record["output"] = output
    return {
        "worker": worker_id,
        **output,
        "changed_files": record["changed_files"],
        "reverted_overseer_edits": reverted,
        "delegations_left": remaining - 1,
    }


if __name__ == "__main__":
    main()
