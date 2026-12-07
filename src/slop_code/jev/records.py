"""Labeled checkpoints from run outputs, for offline gate validation.

Each record holds what the gate would see (spec, code changes, agent report,
commands) and the checkpoint's real test results as labels.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from dataclasses import asdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from slop_code.jev.gate import CommandRun
from slop_code.jev.gate import GateInput
from slop_code.metrics.checkpoint.extractors import get_evaluation_metrics

RUN_NAME = re.compile(
    r"^\d{6}_.+_(?P<thinking>none|low|medium|high)_\d+_[A-Za-z0-9-]+$"
)
CHECKPOINT_DIR = re.compile(r"^checkpoint_(\d+)$")

# Commands that only read files. They say nothing about whether the code works.

READ_ONLY_COMMAND = re.compile(
    r"^(?:/bin/)?(?:bash|sh)\s+-l?c\s+['\"]?\s*"
    r"(?:cd\s+\S+\s*&&\s*)?"
    r"(?:sed\s+-n|cat|head|tail|ls|rg|grep|find|pwd|wc|git\s+(?:status|diff|log|show)|nl|tree|stat)\b"
)


@dataclass
class CheckpointRecord:
    record_id: str
    model: str
    run: str
    harness: str
    thinking: str
    problem: str
    checkpoint: str
    index: int
    spec: str
    file_diffs: dict[str, str]
    agent_report: str | None
    commands: list[dict[str, Any]] | None
    core_pass_rate: float
    strict_pass_rate: float
    isolated_pass_rate: float

    def gate_input(self) -> GateInput:
        runs = (
            None
            if self.commands is None
            else [CommandRun(**run) for run in self.commands]
        )
        return GateInput(
            spec=self.spec,
            file_diffs=self.file_diffs,
            agent_report=self.agent_report,
            commands=runs,
            checkpoint_index=self.index,
        )

    def to_json(self) -> str:
        return json.dumps(asdict(self))

    @classmethod
    def from_json(cls, line: str) -> CheckpointRecord:
        return cls(**json.loads(line))


def harness_name(run: str) -> str:
    if "codex_workflow" in run:
        return "codex_workflow"
    myteam = re.search(r"_MyTeam_(.+)_(?:none|low|medium|high)_\d+_", run)
    if myteam:
        return f"myteam:{myteam.group(1)}"
    if "_codex_" in run:
        return "codex"
    return "other"


def _file_diffs(checkpoint_dir: Path) -> dict[str, str]:
    path = checkpoint_dir / "diff.json"
    if not path.exists():
        return {}
    diffs = json.loads(path.read_text()).get("file_diffs") or {}
    return {
        name: entry.get("diff_text") or ""
        for name, entry in diffs.items()
        if not entry.get("is_binary")
    }


def _codex_transcript(stdout: Path) -> tuple[str | None, list[dict[str, Any]]]:
    """Last agent message and finished commands from a codex JSONL log."""
    report = None
    runs: list[dict[str, Any]] = []
    with stdout.open(errors="replace") as f:
        for line in f:
            if '"item.completed"' not in line:
                continue
            try:
                item = json.loads(line).get("item") or {}
            except json.JSONDecodeError:
                continue
            if item.get("type") == "agent_message":
                report = item.get("text")
            elif item.get("type") == "command_execution":
                if READ_ONLY_COMMAND.match(item.get("command") or ""):
                    continue
                runs.append(
                    {
                        "command": item.get("command") or "",
                        "exit_code": item.get("exit_code"),
                        "output": item.get("aggregated_output") or "",
                    }
                )
    return report, runs


def _codex_workflow_transcript(
    agent_dir: Path,
) -> tuple[str | None, list[dict[str, Any]]] | None:
    """The implementer's view: implement stage plus its fix rounds."""
    stages = sorted((agent_dir / "stages").glob("*_implement")) + sorted(
        (agent_dir / "stages").glob("*_fix_*")
    )
    if not stages:
        return None
    report, runs = None, []
    for stage in stages:
        stdout = stage / "stdout.jsonl"
        if stdout.exists():
            stage_report, stage_runs = _codex_transcript(stdout)
            report = stage_report or report
            runs.extend(stage_runs)
    return report, runs


def _myteam_report(agent_dir: Path) -> str | None:
    """Summary from the last implement or fix session."""
    path = agent_dir / "sessions.jsonl"
    if not path.exists():
        return None
    report = None
    for line in path.read_text().splitlines():
        output = (json.loads(line).get("result") or {}).get("output")
        if isinstance(output, dict) and "summary" in output:
            summary = output["summary"]
            report = (
                summary if isinstance(summary, str) else json.dumps(summary)
            )
    return report


def _agent_view(
    harness: str, agent_dir: Path
) -> tuple[str | None, list[dict[str, Any]] | None]:
    if harness == "codex_workflow":
        view = _codex_workflow_transcript(agent_dir)
        if view is not None:
            return view
    if harness in ("codex", "codex_workflow"):
        stdout = agent_dir / "stdout.jsonl"
        if stdout.exists():
            return _codex_transcript(stdout)
    if harness.startswith("myteam:"):
        return _myteam_report(agent_dir), None
    return None, None


def load_checkpoint(checkpoint_dir: Path) -> CheckpointRecord | None:
    """Build a record, or None when the checkpoint has no usable evaluation."""
    problem_dir = checkpoint_dir.parent
    run_dir = problem_dir.parent
    model = run_dir.parent.name
    match = CHECKPOINT_DIR.match(checkpoint_dir.name)
    name = RUN_NAME.match(run_dir.name)
    prompt = checkpoint_dir / "prompt.txt"
    if not (match and name and prompt.exists()):
        return None

    if not (checkpoint_dir / "evaluation.json").exists():
        return None
    metrics = get_evaluation_metrics(checkpoint_dir)
    if not metrics or metrics["total_tests"] == 0:
        return None
    evaluation = json.loads((checkpoint_dir / "evaluation.json").read_text())
    if evaluation.get("infrastructure_failure"):
        return None

    harness = harness_name(run_dir.name)
    report, runs = _agent_view(harness, checkpoint_dir / "agent")
    return CheckpointRecord(
        record_id=f"{model}/{run_dir.name}/{problem_dir.name}/{checkpoint_dir.name}",
        model=model,
        run=run_dir.name,
        harness=harness,
        thinking=name["thinking"],
        problem=problem_dir.name,
        checkpoint=checkpoint_dir.name,
        index=int(match.group(1)),
        spec=prompt.read_text(errors="replace"),
        file_diffs=_file_diffs(checkpoint_dir),
        agent_report=report,
        commands=runs,
        core_pass_rate=metrics["core_pass_rate"],
        strict_pass_rate=metrics["strict_pass_rate"],
        isolated_pass_rate=metrics["isolated_pass_rate"],
    )


def iter_records(outputs_dir: Path) -> Iterator[CheckpointRecord]:
    for checkpoint_dir in sorted(outputs_dir.glob("*/*/*/checkpoint_*")):
        if checkpoint_dir.is_dir():
            record = load_checkpoint(checkpoint_dir)
            if record is not None:
                yield record
