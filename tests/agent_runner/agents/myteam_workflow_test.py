"""Evidence-based workflow orchestration without myteam or model calls."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType
from types import SimpleNamespace
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[3]
WORKFLOW = ROOT / "configs/workflows/myteam/evidence_based_change/solve.py"


@pytest.fixture
def workflow(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    for name in ("myteam", "myteam.workflows", "scb_myteam"):
        monkeypatch.setitem(sys.modules, name, ModuleType(name))
    monkeypatch.setattr(
        sys.modules["myteam.workflows"],
        "report_workflow_result",
        lambda value: None,
        raising=False,
    )
    bridge = sys.modules["scb_myteam"]
    monkeypatch.setattr(
        bridge,
        "load_request",
        lambda: {"task": "checkpoint task"},
        raising=False,
    )
    monkeypatch.setattr(
        bridge, "run_agent", lambda **kwargs: None, raising=False
    )
    spec = importlib.util.spec_from_file_location("tested_workflow", WORKFLOW)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _clear_review() -> dict[str, Any]:
    return {
        "review": "No concrete defects found within the checked scope.",
        "needs_changes": False,
        "findings": [],
        "questions": [],
        "checks": [{"command": "temporary probe", "result": "passed"}],
    }


def _finding_review() -> dict[str, Any]:
    return {
        **_clear_review(),
        "needs_changes": True,
        "findings": [
            {
                "requirement": "Task requires sorted output.",
                "location": "main.py:plan",
                "reproduction": "Run the CLI with inputs b,a.",
                "expected": "a,b",
                "actual": "b,a",
                "confidence": "high",
            }
        ],
    }


def _run(
    workflow: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    outputs: list[Any],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    calls: list[dict[str, Any]] = []
    reports: list[str] = []

    def run_agent(**kwargs: Any) -> SimpleNamespace:
        calls.append(kwargs)
        index = len(calls) - 1
        assert index < len(outputs), "Workflow exceeded its expected calls"
        return SimpleNamespace(
            output=outputs[index],
            session_id=kwargs.get("session_id", f"session-{index + 1}"),
        )

    monkeypatch.setattr(workflow, "run_agent", run_agent)
    monkeypatch.setattr(workflow, "report_workflow_result", reports.append)
    workflow.main()
    assert len(calls) == len(outputs)
    assert len(reports) == 1
    return calls, json.loads(reports[0])


def test_clear_review_still_gets_final_verification(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls, report = _run(
        workflow,
        monkeypatch,
        [
            {"plan": "scoped"},
            {"summary": "implemented"},
            _clear_review(),
            _clear_review(),
        ],
    )
    assert calls[-1]["prompt"] == workflow.VERIFY_PROMPT
    assert calls[-1]["session_id"] == "session-3"
    assert report["status"] == "verified_within_scope"
    assert report["fixes"] == []
    assert len(report["verifications"]) == 1


def test_fix_resumes_implementer_and_verification_resumes_reviewer(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    finding = _finding_review()
    calls, report = _run(
        workflow,
        monkeypatch,
        [
            {"plan": "scoped"},
            {"summary": "implemented"},
            finding,
            {"summary": "fixed"},
            _clear_review(),
        ],
    )
    assert calls[3]["prompt"] == workflow.FIX_PROMPT
    assert calls[3]["session_id"] == "session-2"
    assert json.loads(calls[3]["input"]["review"]) == finding
    assert calls[4]["session_id"] == "session-3"
    assert json.loads(calls[4]["input"]["implementation"]) == {
        "summary": "fixed"
    }
    assert report["status"] == "verified_within_scope"
    assert report["initial_review"] == finding
    assert report["fixes"] == [{"summary": "fixed"}]


def test_exhausted_fix_budget_reports_unresolved_without_unreviewed_edits(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    finding = _finding_review()
    calls, report = _run(
        workflow,
        monkeypatch,
        [
            {"plan": "scoped"},
            {"summary": "implemented"},
            finding,
            {"summary": "fix one"},
            finding,
            {"summary": "fix two"},
            finding,
        ],
    )
    assert report["status"] == "unresolved"
    assert len(report["fixes"]) == workflow.MAX_FIX_ROUNDS
    assert len(report["verifications"]) == workflow.MAX_FIX_ROUNDS
    assert calls[-1]["prompt"] == workflow.VERIFY_PROMPT
    assert report["final_review"] == finding


def test_final_verification_can_discover_a_defect(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls, report = _run(
        workflow,
        monkeypatch,
        [
            {"plan": "scoped"},
            {"summary": "implemented"},
            _clear_review(),
            _finding_review(),
            {"summary": "fixed"},
            _clear_review(),
        ],
    )
    assert calls[3]["prompt"] == workflow.VERIFY_PROMPT
    assert calls[4]["session_id"] == "session-2"
    assert calls[5]["session_id"] == "session-3"
    assert report["status"] == "verified_within_scope"


@pytest.mark.parametrize(
    "review",
    [
        None,
        {},
        {"needs_changes": False, "findings": []},
        {**_clear_review(), "review": ""},
        {**_clear_review(), "checks": []},
        {**_clear_review(), "needs_changes": "false"},
        {**_clear_review(), "findings": None},
        {**_clear_review(), "findings": ["contradiction"]},
        {**_clear_review(), "needs_changes": True},
        {**_finding_review(), "findings": ["unsupported assertion"]},
        {**_finding_review(), "findings": [{"confidence": "high"}]},
        {
            **_finding_review(),
            "findings": [
                {**_finding_review()["findings"][0], "reproduction": " "}
            ],
        },
    ],
)
def test_malformed_initial_review_is_unverified(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch, review: Any
) -> None:
    _, report = _run(
        workflow,
        monkeypatch,
        [{"plan": "scoped"}, {"summary": "implemented"}, review],
    )
    assert report["status"] == "unverified"
    assert report["fixes"] == []
    assert report["verifications"] == []


def test_malformed_final_verification_is_not_approval(
    workflow: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    _, report = _run(
        workflow,
        monkeypatch,
        [
            {"plan": "scoped"},
            {"summary": "implemented"},
            _finding_review(),
            {"summary": "fixed"},
            None,
        ],
    )
    assert report["status"] == "unverified"


def test_ambiguous_finding_does_not_trigger_speculative_edits(
    workflow: ModuleType,
) -> None:
    review = _finding_review()
    review["findings"][0]["confidence"] = "low"
    assert workflow._review_state(review) == "unverified"
    assert (
        workflow._review_state(
            {
                **_clear_review(),
                "questions": ["Unspecified case remains untested."],
            }
        )
        == "clear"
    )


def test_agent_config_selects_new_workflow() -> None:
    config = yaml.safe_load(
        (ROOT / "configs/agents/myteam_evidence_based_change.yaml").read_text()
    )
    assert config["type"] == "myteam"
    assert (
        ROOT / config["workflow_dir"] / config["workflow_entrypoint"]
        == WORKFLOW
    )
