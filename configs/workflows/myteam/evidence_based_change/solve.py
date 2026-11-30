"""
type: workflow
description: Scoped changes with evidence-based review and final verification.
usage: no arguments; checkpoint inputs are supplied by the benchmark adapter
"""

from __future__ import annotations

import json
from typing import Any

from myteam.workflows import report_workflow_result
from scb_myteam import load_request
from scb_myteam import run_agent

MAX_FIX_ROUNDS = 2

BENCHMARK_CONTEXT = """
You are solving one SlopCodeBench checkpoint. The solution workspace persists,
but conversation context is reset between checkpoints. Work only from this
checkpoint's supplied task and the existing implementation. Do not seek hidden
benchmark tests, evaluator reports, future specs, or earlier-checkpoint logs.
Do not create persistent requirements archives, agent memory, test scaffolding,
or planning/review documents in the solution workspace. Keep stage handoffs in
your structured response. Existing solution behavior is evidence, not an
infallible specification; preserve unrelated behavior unless this task changes it.
Use temporary directories outside the solution workspace or inline commands for
checks. Do not leave generated check files, fixtures, or build artifacts in the
submission. Never delete pre-existing user files merely to clean up your checks.
Official evaluation happens later and is not available to this workflow.
"""

DESIGN_PROMPT = (
    BENCHMARK_CONTEXT
    + """
Inspect the workspace and design the smallest coherent change for the task.
Do not edit solution files. Identify:
- requirements added or explicitly changed by the current specification;
- affected files/functions and their existing behavior;
- the change boundary and unrelated behavior to preserve;
- high-risk interactions and concrete temporary checks, including negative cases;
- small structural changes justified by this feature, if any.
Do not invent missing historical requirements or plan a broad rewrite. Keep the
plan concise and actionable. Treat ambiguities as questions, not new requirements.

Task:
{{ task }}
"""
)

IMPLEMENTATION_PROMPT = (
    BENCHMARK_CONTEXT
    + """
Implement the task using the scoped plan. Inspect existing code before editing.
Where practical, probe affected existing behavior before changing it, then rerun
those probes afterward. Build a coherent implementation: extract focused helpers
when they directly simplify changed logic, but avoid speculative abstractions,
code compression, broad rewrites, and unrelated cleanup. There is no later
unconditional refactoring pass. Use targeted edits; inspect failed edit matches
rather than repeatedly guessing or replacing a file with incomplete content.
Run temporary feature checks and affected-behavior checks. Distinguish a failing
check from unavailable tooling or an untested assumption. Report changed files,
actual commands and observed outcomes, and remaining uncertainty. Do not claim
that compilation or a dry run proves normal execution works.

Task:
{{ task }}

Scoped plan:
{{ plan }}
"""
)

REVIEW_RULES = """
Review independently against the supplied task, not merely the plan or summary.
Inspect the actual changed implementation and execute focused temporary probes.
Do not edit solution files. Check feature behavior, affected inherited behavior,
error paths, and justified structural simplicity; avoid speculative style work.
An actionable finding must have a supported requirement, a code location, a
reproduction command/input, expected versus actual behavior, and high confidence.
For inherited behavior, explain the concrete unintended change and its evidence;
do not invent historical requirements. Put uncertain interpretations in questions,
not mandatory findings. Contradictions must be resolved using task text and
observations, not another unsupported interpretation. A justified small design
improvement is not by itself a correctness defect.
Return findings as a list of objects with non-empty string fields: requirement,
location, reproduction, expected, actual, confidence (exactly 'high'). Include a
checks list describing commands and observed results, and a questions list for
ambiguities/unverified risks. Set needs_changes to a JSON boolean: true only for
concrete actionable findings, false only when findings is empty. Say explicitly
what was and was not verified; no hidden-test or complete-correctness claims.
"""

REVIEW_PROMPT = (
    BENCHMARK_CONTEXT
    + REVIEW_RULES
    + """
This is the initial evidence-based review. Prioritize consequential defects in
the change boundary rather than searching for reasons to request another round.

Task:
{{ task }}

Scoped plan:
{{ plan }}

Implementation evidence:
{{ implementation }}
"""
)

FIX_PROMPT = (
    BENCHMARK_CONTEXT
    + """
Address the actionable review findings in your existing implementation session.
Reproduce each issue first. Make narrow fixes and rerun the reproduction plus
nearby behavior checks. Do not reopen the whole design or add unrelated cleanup.
Do not blindly accept a reviewer assertion: if it conflicts with the task or
cannot be reproduced, explain the disagreement with concrete evidence instead
of changing behavior speculatively. Report findings addressed or disputed,
changed files, actual commands/outcomes, and remaining uncertainty.

Task:
{{ task }}

Scoped plan:
{{ plan }}

Review evidence:
{{ review }}
"""
)

VERIFY_PROMPT = (
    BENCHMARK_CONTEXT
    + REVIEW_RULES
    + """
Resume your existing review; verify the actual final workspace. Check that prior
findings were fixed or convincingly rebutted and inspect fixes for nearby
regressions. Reuse your earlier probes and reasoning instead of restarting the
interpretation debate. When no fixes were requested, confirm the submitted state
and the most important checks. Only concrete unresolved defects or regressions
introduced by edits justify further changes. Report remaining uncertainties
honestly. This is the last stage unless concrete findings require a bounded fix;
no refactor or other solution editing will follow a clear verification.

Task:
{{ task }}

Latest implementation evidence:
{{ implementation }}

Previous review:
{{ review }}
"""
)

IMPLEMENTATION_OUTPUT = {
    "summary": "Changed files, implementation decisions, and uncertainty.",
    "checks": "List of actual commands and observed outcomes; note gaps.",
}
REVIEW_OUTPUT = {
    "review": "Concise evidence-based assessment and verification limits.",
    "findings": "List of actionable finding objects with the required fields.",
    "questions": "List of ambiguities or unverified risks, not mandatory fixes.",
    "checks": "List of actual commands and observed outcomes; note gaps.",
    "needs_changes": "JSON boolean: whether concrete actionable defects remain.",
}
FINDING_FIELDS = (
    "requirement",
    "location",
    "reproduction",
    "expected",
    "actual",
    "confidence",
)


def _as_text(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True)


def _review_state(value: Any) -> str:
    """Never interpret missing/malformed review evidence as approval."""
    if not isinstance(value, dict):
        return "unverified"
    if not isinstance(value.get("review"), str) or not value["review"].strip():
        return "unverified"
    if not isinstance(value.get("checks"), list) or not value["checks"]:
        return "unverified"
    requested = value.get("needs_changes")
    findings = value.get("findings")
    if not isinstance(requested, bool) or not isinstance(findings, list):
        return "unverified"
    if not requested:
        return "unverified" if findings else "clear"
    if not findings:
        return "unverified"
    for finding in findings:
        if not isinstance(finding, dict) or any(
            not isinstance(finding.get(field), str)
            or not finding[field].strip()
            for field in FINDING_FIELDS
        ):
            return "unverified"
        if finding["confidence"] != "high":
            return "unverified"
    return "changes_requested"


def _session_id(result: Any) -> str:
    if not isinstance(result.session_id, str) or not result.session_id:
        raise RuntimeError("A managed session ID is required for continuation")
    return result.session_id


def main() -> None:
    task = load_request()["task"]
    design = run_agent(
        prompt=DESIGN_PROMPT,
        input={"task": task},
        output={
            "plan": "Scoped plan, affected behavior, checks, and questions."
        },
    )
    plan = _as_text(design.output)
    implementation = run_agent(
        prompt=IMPLEMENTATION_PROMPT,
        input={"task": task, "plan": plan},
        output=IMPLEMENTATION_OUTPUT,
    )
    implementation_session = _session_id(implementation)
    review = run_agent(
        prompt=REVIEW_PROMPT,
        input={
            "task": task,
            "plan": plan,
            "implementation": _as_text(implementation.output),
        },
        output=REVIEW_OUTPUT,
    )
    reviewer_session = _session_id(review)
    initial_review = review.output
    fixes = []
    verifications = []
    for _ in range(MAX_FIX_ROUNDS + 1):
        state = _review_state(review.output)
        if state == "unverified":
            break
        if state == "changes_requested":
            if len(fixes) == MAX_FIX_ROUNDS:
                break
            implementation = run_agent(
                prompt=FIX_PROMPT,
                input={
                    "task": task,
                    "plan": plan,
                    "review": _as_text(review.output),
                },
                output=IMPLEMENTATION_OUTPUT,
                session_id=implementation_session,
            )
            fixes.append(implementation.output)
        review = run_agent(
            prompt=VERIFY_PROMPT,
            input={
                "task": task,
                "implementation": _as_text(implementation.output),
                "review": _as_text(review.output),
            },
            output=REVIEW_OUTPUT,
            session_id=reviewer_session,
        )
        verifications.append(review.output)
        if _review_state(review.output) != "changes_requested":
            break

    state = _review_state(review.output)
    status = {
        "clear": "verified_within_scope",
        "changes_requested": "unresolved",
        "unverified": "unverified",
    }[state]
    report_workflow_result(
        _as_text(
            {
                "status": status,
                "scope": "Local checks only; official evaluation runs later.",
                "design": design.output,
                "implementation": implementation.output,
                "initial_review": initial_review,
                "fixes": fixes,
                "verifications": verifications,
                "final_review": review.output,
            }
        )
    )


if __name__ == "__main__":
    main()
