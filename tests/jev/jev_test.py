"""Tests for the Jev client, gate and offline records."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

import pytest

from slop_code.jev import CommandRun
from slop_code.jev import GateInput
from slop_code.jev import GatePolicy
from slop_code.jev import JevClient
from slop_code.jev import QuestionSet
from slop_code.jev import build_state
from slop_code.jev.client import answer_value
from slop_code.jev.gate import code_features
from slop_code.jev.gate import format_commands
from slop_code.jev.gate import format_diff
from slop_code.jev.records import harness_name
from slop_code.jev.records import load_checkpoint

QUESTIONS = QuestionSet.from_mapping(
    {
        "version": "t1",
        "questions": {
            "missing": {
                "type": "noul",
                "instructions": "Is something missing?",
                "criteria": {"true": "Yes.", "false": "No."},
            },
            "done": {
                "type": "score",
                "instructions": "How complete?",
                "criteria": ["none", "half", "all"],
            },
            "off": {"type": "noul", "instructions": "x", "enabled": False},
        },
    }
)


def test_question_set_skips_disabled_and_builds_types():
    assert list(QUESTIONS.questions) == ["missing", "done"]
    dumped = QUESTIONS.questions["missing"].model_dump(mode="json")
    assert dumped["criteria"] == {"true": "Yes.", "false": "No."}


def test_format_diff_orders_source_before_tests_and_skips_locks():
    diffs = {
        "tests/test_app.py": "+def test_x(): pass",
        "uv.lock": "+lock",
        "app.py": "--- app.py\n+++ app.py\n@@ -1 +1 @@\n+print(1)\n\n+print(2)",
    }
    text = format_diff(diffs)
    assert text.index("app.py") < text.index("tests/test_app.py")
    assert "lock" not in text
    assert "+print(1)\n+print(2)" in text


def test_format_diff_respects_budget():
    text = format_diff({"a.py": "+" + "x" * 5000, "b.py": "+y"}, budget=1000)
    assert "characters omitted" in text
    assert "more files omitted" in text


def test_format_commands_distinguishes_missing_and_empty():
    assert format_commands(None) == "Not recorded for this harness."
    assert format_commands([]) == "The agent ran no commands."
    runs = format_commands([CommandRun("pytest", 1, "E" * 2000)])
    assert runs[0]["exit_code"] == 1
    assert runs[0]["output_tail"].endswith("E" * 10)


def test_build_state_and_code_features():
    gate_input = GateInput(
        spec="Spec",
        file_diffs={"a.py": "+x"},
        agent_report=None,
        commands=[CommandRun("pytest", 0), CommandRun("python a.py", 2)],
        checkpoint_index=3,
    )
    state = build_state(gate_input)
    assert set(state) == {
        "spec",
        "code_changes",
        "agent_report",
        "agent_commands",
    }
    assert state["agent_report"] == "None."
    features = code_features(gate_input)
    assert features["n_commands"] == 2
    assert features["n_failed_commands"] == 1
    assert features["checkpoint_index"] == 3


def test_answer_value_normalizes_scores():
    assert answer_value({"type": "noul", "noul": 0.25}) == 0.25
    score = {
        "type": "score",
        "score": 1.0,
        "legend": {"0": "a", "1": "b", "2": "c"},
    }
    assert answer_value(score) == 0.5


def test_gate_policy_round_trip(tmp_path: Path):
    policy = GatePolicy(
        question_version="t1",
        intercept=0.0,
        coefficients={"jev.missing": 2.0},
        means={"jev.missing": 0.5},
        scales={"jev.missing": 0.25},
        threshold=0.5,
    )
    path = tmp_path / "policy.json"
    policy.save(path)
    loaded = GatePolicy.load(path)
    assert loaded.probability({"jev.missing": 0.5}) == pytest.approx(0.5)
    assert loaded.needs_review({"jev.missing": 0.9})
    assert not loaded.needs_review({"jev.missing": 0.1})


class FakeJev(JevClient):
    """Answers every Noul with 0.7 and counts requests."""

    async def _request(self, state, questions):
        self.usage.requests += 1
        return {qid: {"type": "noul", "noul": 0.7} for qid in questions}


def test_client_caches_per_question(tmp_path: Path):
    cache = tmp_path / "cache.jsonl"
    state = {"spec": "s"}
    one = {"missing": QUESTIONS.questions["missing"]}

    client = FakeJev(cache_path=cache)
    asyncio.run(client.ask(state, one))
    asyncio.run(client.ask(state, one))
    assert client.usage.requests == 1
    assert client.usage.cached_answers == 1

    reloaded = FakeJev(cache_path=cache)
    answers = asyncio.run(reloaded.ask(state, one))
    assert answers["missing"]["noul"] == 0.7
    assert reloaded.usage.requests == 0


def test_harness_name():
    assert harness_name("261123_cfgpipe_codex_just-solve_low_1_u") == "codex"
    assert (
        harness_name("261126_sith_MyTeam_Triple_Triage_medium_1_u")
        == "myteam:Triple_Triage"
    )
    assert (
        harness_name("261203_dag_execution_codex_workflow_just-solve_low_1_u")
        == "codex_workflow"
    )


def test_load_checkpoint_reads_labels_and_codex_commands(tmp_path: Path):
    checkpoint = (
        tmp_path
        / "gpt-x"
        / "261123_demo_codex_just-solve_low_1_user"
        / "demo"
        / "checkpoint_2"
    )
    (checkpoint / "agent").mkdir(parents=True)
    (checkpoint / "prompt.txt").write_text("Do the thing.")
    (checkpoint / "evaluation.json").write_text(
        json.dumps(
            {
                "pass_counts": {"Core": 1, "Regression": 2},
                "total_counts": {"Core": 2, "Regression": 2},
                "infrastructure_failure": False,
            }
        )
    )
    (checkpoint / "diff.json").write_text(
        json.dumps(
            {"file_diffs": {"a.py": {"diff_text": "+x", "is_binary": False}}}
        )
    )
    events = [
        {
            "type": "item.completed",
            "item": {
                "type": "command_execution",
                "command": "/bin/bash -lc 'cat a.py'",
                "exit_code": 0,
            },
        },
        {
            "type": "item.completed",
            "item": {
                "type": "command_execution",
                "command": "/bin/bash -lc 'python a.py'",
                "exit_code": 1,
                "aggregated_output": "Traceback",
            },
        },
        {
            "type": "item.completed",
            "item": {"type": "agent_message", "text": "Done."},
        },
    ]
    (checkpoint / "agent" / "stdout.jsonl").write_text(
        "\n".join(json.dumps(e) for e in events)
    )

    record = load_checkpoint(checkpoint)
    assert record is not None
    assert record.harness == "codex"
    assert record.thinking == "low"
    assert record.index == 2
    assert record.core_pass_rate == 0.5
    assert record.agent_report == "Done."
    assert [r["command"] for r in record.commands] == [
        "/bin/bash -lc 'python a.py'"
    ]
    assert record.file_diffs == {"a.py": "+x"}


def test_load_checkpoint_skips_unevaluated(tmp_path: Path):
    checkpoint = (
        tmp_path / "m" / "261123_demo_codex_x_low_1_u" / "demo" / "checkpoint_1"
    )
    checkpoint.mkdir(parents=True)
    (checkpoint / "prompt.txt").write_text("Spec")
    assert load_checkpoint(checkpoint) is None
