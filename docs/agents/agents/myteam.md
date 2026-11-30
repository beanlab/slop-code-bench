# Myteam Python workflows

The `myteam` agent runs a complete Python workflow for each benchmark
checkpoint. The workflow can launch several PI sessions to build a solution in
the benchmark workspace. The benchmark evaluates the resulting files normally.
The default `configs/agents/myteam.yaml` uses a single-session example; the
`configs/agents/myteam_design_implement_review.yaml` config selects a simple
three-session design, implementation, and review workflow.

The default integration pins myteam `0.3.21` and PI `1.6.0`.
PI requires Node.js 22.19.0 or newer; the Docker base provides Node.js 22.21.1.

## Configuration

```yaml
type: myteam
version: "0.3.21"
pi_version: "1.6.0"
python: python
workflow_dir: configs/workflows/myteam/example
workflow_entrypoint: solve.py
workflow_args: []
timeout: 7200
idle_timeout: 600
env: {}
cost_limits:
  cost_limit: 20
  net_cost_limit: 50
  step_limit: 0
```

`workflow_dir` is a host directory resolved from the command's working directory.
`workflow_entrypoint` must point inside that directory. Supporting files in the
directory are staged with the workflow, outside the solution workspace. Workflow
code runs with the solution workspace as its current directory, so relative
solution paths address the files that will be evaluated.

The `python` executable is used inside the selected execution environment. For
local execution it can be an absolute interpreter path, such as the Python in a
conda environment containing myteam. Local execution also requires `pi` on PATH;
set `env.PATH` when using a separately installed CLI. The Docker template installs
the pinned packages for container execution.

Example:

```bash
uv run slop-code run \
  --agent configs/agents/myteam.yaml \
  --model anthropic/sonnet-4.5 \
  --problem file_backup
```

Use the standard provider API-key setup. File-based authentication is not
supported by this initial adapter. Local and container execution use an isolated
home directory so personal myteam defaults and agent sessions are not reused.

## Writing a workflow

Use the staged `scb_myteam` helper for every managed session:

```python
from scb_myteam import load_request
from scb_myteam import run_agent

request = load_request()
result = run_agent(
    prompt="{{ task }}",
    input={"task": request["task"]},
    output={"summary": "Describe the implemented solution."},
)
```

The request includes `task`, `model`, and `reasoning`. The helper supplies the
selected model and reasoning to PI and forces `interactive=False`. Additional
PI `run_agent` options can be supplied explicitly. Session results have the normal
myteam interface, so later workflow stages can use `result.output` or resume
`result.session_id`. Forked sessions (`fork=True`) are unsupported in this MVP.

Workflows start through `myteam start`, preserving myteam's supervisor and nested
workflow behavior. Use `report_workflow_result(...)` to return caller-facing text;
ordinary printed output is display/logging. Nested workflows must also use the
helper to participate in benchmark usage accounting.

See [the single-session example](../../../configs/workflows/myteam/example/solve.py),
[the design/implement/review workflow](../../../configs/workflows/myteam/design_implement_review/solve.py),
and [the implementation plan](../myteam-mvp-plan.md).

## Design, implement, and review workflow

Run the included three-stage workflow by selecting its agent config:

```bash
uv run slop-code run \\
  --agent configs/agents/myteam_design_implement_review.yaml \\
  --model anthropic/sonnet-4.5 \\
  --problem file_backup
```

It starts with a read-only design stage, then runs implementation and
read-only review stages. When the review requests changes, its findings are
passed back to a new implementation session and the result is reviewed again.
The workflow allows up to three review rounds; if issues remain after the last
round, the report marks the work as not approved and includes the final
findings. Each stage counts as a session for usage and cost accounting.

## Evidence-based change workflow

Select `configs/agents/myteam_evidence_based_change.yaml` to run
[`evidence_based_change`](../../../configs/workflows/myteam/evidence_based_change/solve.py):

```bash
uv run slop-code run \
  --agent configs/agents/myteam_evidence_based_change.yaml \
  --model anthropic/sonnet-4.5 \
  --problem file_backup
```

The stages are read-only inspection/design, implementation, independent
read-only review, and final verification. Reviews must support actionable
findings with a requirement, location, reproduction, expected/actual behavior,
and high confidence. Ambiguities are reported separately rather than becoming
speculative edits. Fixes resume the implementation session; verification resumes
the original reviewer session to reduce contradictory reinterpretations.

At most two fix rounds are allowed, each followed by verification. Even an
initially clear review gets a final verification. There is no unconditional
refactor or editing stage after verification: necessary structural improvements
belong in the scoped implementation. The report distinguishes
`verified_within_scope`, `unresolved`, and `unverified`; missing or malformed
review evidence never counts as approval. These are local workflow assessments,
not official correctness scores or benchmark progression policies.

Stage handoffs stay in structured session responses. Prompts prohibit persistent
requirements archives, agent memory, and new test scaffolding in the solution
workspace. Agents use inline checks or temporary directories outside that
workspace and retain evidence in their normal transcripts. They are not given
hidden tests, evaluation feedback, or earlier checkpoint specifications. These
are agent instructions, not additional filesystem sandbox restrictions.

## Workflow provenance and reporting

The benchmark prompt template prepares `load_request()["task"]`; it is not
necessarily the prompt sent to a model. Workflows can construct multiple
prompts, use prompt files, or generate instructions from earlier results.

For `slop-code run`, the workflow directory is snapshotted once under
`<run>/workflows/<sha256>/` before workers start. All workers execute copies of
that snapshot. `config.yaml` retains the original source directory and records
`workflow` metadata: name, source directory, entrypoint, arguments, content
hash, and resolved myteam/backend versions. The hash covers relative file
names and file bytes, excluding `.git`, `__pycache__`, and `*.pyc` files.
Include imported helpers and prompt resources inside `workflow_dir` to preserve
them; external files and dependencies are not captured by this snapshot.

Each checkpoint's agent artifacts also contain `workflow/` and `workflow.json`,
preserved from the staged bundle rather than reread from the original source.
These are retained on workflow failure as well as success.

Run summaries identify myteam execution with `workflow`, `execution_kind`, and
`execution_identity`; their `prompt` is null and `task_template` retains the
benchmark task-template name. Dashboard grouping and variance reports use
workflow identity, including content and invocation settings. Default output
names use the workflow directory name rather than the task-template name;
`${workflow}` is also available in custom output templates. Ordinary agents
continue to use prompt-template identity.

Resume validation rejects changes to workflow contents, entrypoint, or
arguments. Older runs without saved workflow contents are reported with an
`unrecorded` hash; the benchmark does not pretend today's source files were
used in those runs. Native session transcripts remain the record of actual
messages, including dynamically generated prompts.

## Accounting and artifacts

The helper records session results, including transcripts and raw usage, in
`sessions.jsonl`. The adapter aggregates usage and exposes per-session usage to
the benchmark. Resumed native sessions report cumulative usage; the integration
subtracts earlier recorded totals rather than charging the same tokens twice.

### Reasoning-token telemetry

Managed PI sessions load the bundled `usage_telemetry.ts` extension explicitly
(requires PI 1.6.0 or newer). It observes provider usage events and preserves
reported reasoning counts on finalized assistant messages as `usage.reasoning`.
Myteam's existing parser reads that field into `reasoning_output_tokens`, and
the normal resume-delta accounting handles it alongside the other token counts.
PI 1.6.0 also supplies native reasoning counts for supported providers; the
extension leaves those intact when no raw breakdown is available.

The extension recognizes OpenAI Chat Completions and Responses reasoning usage
(including compatible APIs), and Google thought-token usage. It does not
estimate counts from thinking text. Reasoning tokens are a subset of output:
output totals, total tokens, and costs are not increased by these counts.

`usage_telemetry/<invocation-id>.jsonl` contains one usage-only audit record per
finalized assistant reply. Repeated cumulative stream snapshots replace rather
than add to one another, and response IDs separate replies and retries. Each
managed invocation, including a resumed session, gets its own artifact. These
records are not another source of additive usage; benchmark totals come from
the native session parser. The loaded extension is also saved in checkpoint
artifacts for reproducibility.

`provider_reasoning_output_tokens` is `null` when the provider did not expose a
usable separate count, and `0` for an explicit zero. `reasoning_output_tokens`
contains the effective native-message count, or `null` if unavailable;
`reasoning_source` identifies `provider`, `pi`, or `unavailable`. PI can normalize
an absent provider count to zero, so a `pi` zero is not proof of zero reasoning.
The benchmark's existing numeric summary still defaults missing counts to zero.
The audit records never contain prompts, response text, raw events, or keys.
They cover finalized assistant replies, not auxiliary calls such as compaction,
and an interrupted reply may have no audit record. Artifact write failures are
nonfatal and do not prevent native reasoning accounting.

### Other artifacts and limits

Checkpoint artifacts include available session records and captured process
output. Artifacts are retained when a workflow fails, times out, or is
interrupted. Captured stdout and stderr are written incrementally, so output
received before an interruption is retained.

PI writes native session JSONL files directly under `native_sessions/` while it
runs. These files retain the agent's messages and tool activity even when the
managed session has not returned a `SessionResult`. The integration uses the
native session header and usage records to recover session metadata when
myteam's normal session lookup cannot find it. Resumed session IDs resolve back
to these preserved files.

`events.jsonl` records workflow and session starts, finishes, and failures as
they occur. A `session_started` event without a matching completion event means
the session did not return; it does not establish that the benchmark is stuck
in final cleanup. `idle_timeout.txt` distinguishes an inactivity failure from
the overall checkpoint timeout, and `error.txt` contains its diagnostic.

Dollar budgets are checked before and after managed sessions. They do not stop
an individual running session at an exact dollar amount. `timeout` limits total
elapsed execution time for one checkpoint. `idle_timeout` limits the time a
workflow may make no recorded progress; its default is 600 seconds. Set it to
`0` to disable the inactivity limit for workloads with long, quiet operations.
Session lifecycle events and changes to `native_sessions/` files count as
progress. Console silence alone does not imply inactivity, and the watchdog's
own checks do not reset the inactivity deadline.
An inactivity timeout reports an error and closes the managed workflow rather
than leaving the benchmark waiting for the full checkpoint timeout.

Model/tool step limits are unsupported;
nonzero `step_limit` values are rejected. Usage and estimated costs depend on
myteam's native session parsers; missing telemetry must be investigated before
using cost results for comparisons. An empty usage record or zero displayed
cost does not establish that a provider charged nothing. Session files that
were not preserved by an earlier run cannot be reconstructed from its zero
usage totals.

Calling `myteam.run_agent` directly bypasses the helper's accounting and budget
checks. Workflows must use `scb_myteam.run_agent` for this MVP.

Run optional installed-package smoke tests by setting `SCB_MYTEAM_TEST_PYTHON`
to an interpreter containing myteam. These exercise the real supervisor and
nested workflows without contacting a model provider.

To smoke-test the real PI extension against a local fake API (no credentials
or external model calls), set `SCB_PI_TEST_BINARY` to a PI 1.6.0+ executable:

```bash
SCB_PI_TEST_BINARY=/path/to/pi uv run pytest -q \\
  tests/agent_runner/agents/myteam_telemetry_integration_test.py
```

The extension's event-host unit tests require Node.js 22.19.0 or newer and skip
when it is unavailable.

## Resuming an interrupted run

Use the saved run directory to resume with the same model and configuration:

```bash
uv run slop-code run --resume outputs/<model>/<run-directory>
```

Resume validates saved checkpoint artifacts and prompts before reusing them.
If Ctrl+C left an all-skipped summary, completed inference results and snapshots
can still establish the last completed checkpoint. Resume restores that
checkpoint's snapshot and runs the interrupted checkpoint again.
