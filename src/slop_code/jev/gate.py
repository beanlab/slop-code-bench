"""Checkpoint gate: ask Jev whether an implementation likely needs review.

The gate sees what a harness has after the implement stage: the spec, the
code changes, the agent's final report and the commands it ran. Jev answers a
question set about that state, code adds cheap size features, and a fitted
logistic policy turns both into a probability that the checkpoint is broken.
"""

from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from dataclasses import dataclass
from dataclasses import field
from pathlib import Path
from typing import Any

import yaml
from typesafe_sdk import Noul
from typesafe_sdk import NoulCriteria
from typesafe_sdk import Score

from slop_code.jev.client import JevClient
from slop_code.jev.client import Question
from slop_code.jev.client import answer_value

# Character budgets per state field. About 3.5 characters per token keeps
# the default state under Jev's 32k-token per-question limit.

SPEC_BUDGET = 16_000
DIFF_BUDGET = 60_000
REPORT_BUDGET = 4_000
COMMANDS_BUDGET = 8_000
COMMAND_OUTPUT_TAIL = 600
MAX_COMMANDS = 25

SKIPPED_DIFF_NAMES = {
    "uv.lock",
    "poetry.lock",
    "package-lock.json",
    "DESIGN.md",
}
TEST_PATH = re.compile(r"(^|/)(tests?/|test_[^/]*$|[^/]*_test\.py$)")
DOUBLED_NEWLINE = re.compile(r"\n\n(?=[ +\-@])")


@dataclass(frozen=True)
class CommandRun:
    command: str
    exit_code: int | None
    output: str = ""


@dataclass
class GateInput:
    spec: str
    file_diffs: Mapping[str, str]
    agent_report: str | None = None
    commands: list[CommandRun] | None = None
    checkpoint_index: int = 1


def _clip(text: str, budget: int, *, keep: str = "head") -> str:
    if len(text) <= budget:
        return text
    dropped = len(text) - budget
    note = f"\n[... {dropped} characters omitted ...]\n"
    if keep == "tail":
        return note + text[-budget:]
    return text[:budget] + note


def _diff_order(path: str) -> tuple[int, str]:
    return (1 if TEST_PATH.search(path) else 0, path)


def format_diff(
    file_diffs: Mapping[str, str], budget: int = DIFF_BUDGET
) -> str:
    """Join file diffs, source files before tests, within a character budget."""
    parts: list[str] = []
    used = 0
    paths = sorted(
        (p for p in file_diffs if Path(p).name not in SKIPPED_DIFF_NAMES),
        key=_diff_order,
    )
    for index, path in enumerate(paths):
        text = DOUBLED_NEWLINE.sub("\n", file_diffs[path]).strip()
        if not text:
            continue
        remaining = budget - used
        if remaining <= 200:
            parts.append(f"[... {len(paths) - index} more files omitted ...]")
            break
        if not text.startswith("---"):
            text = f"--- {path}\n+++ {path}\n{text}"
        clipped = _clip(text, remaining)
        parts.append(clipped)
        used += len(clipped)
    return "\n\n".join(parts) if parts else "No code changes."


def format_commands(
    runs: list[CommandRun] | None,
) -> list[dict[str, Any]] | str:
    if runs is None:
        return "Not recorded for this harness."
    if not runs:
        return "The agent ran no commands."
    formatted = []
    used = 0
    for run in runs[-MAX_COMMANDS:]:
        entry = {
            "command": run.command[:300],
            "exit_code": run.exit_code,
            "output_tail": _clip(run.output, COMMAND_OUTPUT_TAIL, keep="tail"),
        }
        used += len(json.dumps(entry))
        if used > COMMANDS_BUDGET:
            break
        formatted.append(entry)
    return formatted


def build_state(gate_input: GateInput) -> dict[str, Any]:
    return {
        "spec": _clip(gate_input.spec, SPEC_BUDGET),
        "code_changes": format_diff(gate_input.file_diffs),
        "agent_report": _clip(
            gate_input.agent_report or "None.", REPORT_BUDGET
        ),
        "agent_commands": format_commands(gate_input.commands),
    }


def code_features(gate_input: GateInput) -> dict[str, float]:
    """Features code can compute exactly; Jev is never asked these."""
    runs = gate_input.commands
    diff_chars = sum(len(text) for text in gate_input.file_diffs.values())
    return {
        "log_spec_chars": math.log1p(len(gate_input.spec)),
        "log_diff_chars": math.log1p(diff_chars),
        "checkpoint_index": float(gate_input.checkpoint_index),
        "has_commands": 0.0 if runs is None else 1.0,
        "n_commands": float(len(runs or [])),
        "n_failed_commands": float(
            sum(1 for r in runs or [] if r.exit_code not in (0, None))
        ),
    }


@dataclass
class QuestionSet:
    version: str
    questions: dict[str, Question]

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> QuestionSet:
        questions: dict[str, Question] = {}
        for qid, spec in data["questions"].items():
            if spec.get("enabled", True) is False:
                continue
            questions[qid] = _make_question(spec)
        return cls(
            version=str(data.get("version", "unversioned")), questions=questions
        )


def _make_question(spec: Mapping[str, Any]) -> Question:
    kind = spec["type"]
    instructions = spec["instructions"]
    criteria = spec.get("criteria")
    if kind == "noul":
        if criteria is None:
            return Noul(instructions=instructions)
        return Noul(
            instructions=instructions,
            criteria=NoulCriteria(
                true=criteria["true"], false=criteria["false"]
            ),
        )
    if kind == "score":
        return Score(instructions=instructions, criteria=list(criteria))
    raise ValueError(f"Unsupported question type: {kind}")


def load_questions(path: Path) -> QuestionSet:
    with path.open() as f:
        return QuestionSet.from_mapping(yaml.safe_load(f))


async def jev_features(
    client: JevClient, gate_input: GateInput, questions: QuestionSet
) -> dict[str, float]:
    answers = await client.ask(build_state(gate_input), questions.questions)
    return {f"jev.{qid}": answer_value(a) for qid, a in answers.items()}


@dataclass
class GatePolicy:
    """Standardized logistic model over gate features.

    `threshold` is the broken-probability at or above which a harness should
    run review. Fit it offline with scripts/jev_gate_eval.py.
    """

    question_version: str
    intercept: float
    coefficients: dict[str, float]
    means: dict[str, float]
    scales: dict[str, float]
    threshold: float = 0.5
    meta: dict[str, Any] = field(default_factory=dict)

    def probability(self, features: Mapping[str, float]) -> float:
        z = self.intercept
        for name, weight in self.coefficients.items():
            scale = self.scales.get(name) or 1.0
            z += weight * (features[name] - self.means.get(name, 0.0)) / scale
        return 1.0 / (1.0 + math.exp(-z))

    def needs_review(self, features: Mapping[str, float]) -> bool:
        return self.probability(features) >= self.threshold

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.__dict__, indent=2, sort_keys=True))

    @classmethod
    def load(cls, path: Path) -> GatePolicy:
        return cls(**json.loads(path.read_text()))
