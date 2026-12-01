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
Do not edit solution files. Return a concise plan with these sections:
- Changed requirements: only behavior added or changed by this checkpoint.
- Affected behavior: relevant files/functions, their observable current
  behavior, and unrelated behavior to preserve.
- Interaction checks: choose at most four high-value interactions between
  changed behavior and existing rules. For each, give one temporary probe and
  expected outcome; include negative cases where relevant. Combine related cases
  where practical. Do not enumerate every imaginable input.
- Unverified assumptions: ambiguities or external behavior not established by
  the task, phrased as questions rather than new requirements.
- Small structural changes justified by this feature, if any.
Do not invent missing historical requirements or plan a broad rewrite. Keep the
plan concise and actionable. Base checks only on this task and observable
workspace behavior.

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
Run focused temporary feature and affected-behavior checks, prioritizing the
interaction checks in the scoped plan. Aim for three to five probes total; do
not exceed five unless a concrete task-specific risk requires it, and explain
why. Combine related cases where practical. For each probe, report a concise
setup, command, and observed outcome; distinguish checks that ran from
unavailable tooling or untested assumptions. Keep this probe ledger in your
structured response only; do not create persistent test or planning artifacts
in the workspace. Report changed files and remaining
uncertainty. Do not claim that compilation or a dry run proves normal execution
works.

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
and error paths; avoid speculative style work. Reuse probes from the handoff
where useful and limit this review to at most five focused probes, unless a
concrete task-specific risk justifies more; state why if exceeding that budget.
An actionable finding must have a supported requirement, a code location, a
reproduction command/input, expected versus actual behavior, and high
confidence.
Actually run the stated reproduction: a finding is valid only if the observed
actual result contradicts the expected result. If the reproduction passes or
actual matches expected, omit the finding; do not infer a defect solely from a
code pattern or unverified interpretation. For inherited behavior, explain the
concrete unintended change and its evidence; do not invent historical
requirements. Put uncertain interpretations in questions, not mandatory
findings. Contradictions must be resolved using task text and observations, not
another unsupported interpretation. A justified small design improvement is not
by itself a correctness defect.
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
Reproduce each issue before changing code. If the exact finding does not
reproduce and observed behavior matches the requirement, do not change code for
that finding. Report it as disputed with the exact command and output; ask for
clarification in the handoff rather than making a preventive or speculative
patch. Only address a separate defect if it is independently reproduced and
supported by the task. For reproduced findings, make narrow fixes, then rerun
each original reproduction and the smallest relevant set of interaction checks
from the scoped plan. Check that the fix preserves adjacent priority, filtering,
or error behavior it could affect. Report pre-fix and post-fix outcomes
separately; do not claim a fix based on inspection alone. Do not reopen the
whole design or add unrelated cleanup. Report findings addressed or disputed,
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
    "checks": (
        "At most five concise probe entries: setup, command, observed outcome; "
        "distinguish unrun checks and assumptions."
    ),
}
REVIEW_OUTPUT = {
    "review": "Concise evidence-based assessment and verification limits.",
    "findings": "List of actionable finding objects with the required fields.",
    "questions": "List of ambiguities or unverified risks, not mandatory fixes.",
    "checks": (
        "At most five concise probe entries: setup, command, observed outcome; "
        "distinguish unrun checks and assumptions."
    ),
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
            "plan": (
                "Concise plan with changed requirements, affected behavior, at "
                "most four high-value interaction probes and expected "
                "outcomes, and unverified assumptions."
            )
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
