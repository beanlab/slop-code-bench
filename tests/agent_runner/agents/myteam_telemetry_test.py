"""Run the portable PI telemetry extension with a small event host."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

from slop_code.agent_runner.agents.myteam import scb_myteam

EXTENSION = Path(scb_myteam.__file__).with_name("usage_telemetry.ts")
HOST = """
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const { default: extension } = await import(pathToFileURL(process.argv[1]));
const input = JSON.parse(readFileSync(0, 'utf8'));
const handlers = new Map();
extension({
    registerFlag() {},
    getFlag: () => input.path,
    on(name, handler) {
        handlers.set(name, [...(handlers.get(name) ?? []), handler]);
    },
});
const messages = [];
for (const event of input.events) {
    for (const handler of handlers.get(event.type) ?? []) {
        const result = await handler(event, {
            sessionManager: { getSessionId: () => 'native-session' },
        });
        if (result?.message) event.message = result.message;
    }
    if (event.type === 'message_end') messages.push(event.message);
}
console.log(JSON.stringify(messages));
"""


@pytest.fixture
def node() -> str:
    binary = shutil.which("node")
    if binary is None:
        pytest.skip("PI telemetry tests require Node.js >=22.19")
    version = subprocess.check_output(  # noqa: S603
        [binary, "--version"], text=True
    )
    parts = tuple(int(part) for part in version.strip().lstrip("v").split("."))
    if parts < (22, 19, 0):
        pytest.skip("PI telemetry tests require Node.js >=22.19")
    return binary


def _run(
    node: str, path: Path, events: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], str]:
    completed = subprocess.run(  # noqa: S603 - runs our extension event host.
        [
            node,
            "--experimental-strip-types",
            "--input-type=module",
            "-e",
            HOST,
            str(EXTENSION),
        ],
        input=json.dumps({"path": str(path), "events": events}),
        text=True,
        capture_output=True,
        timeout=10,
        check=True,
    )
    return json.loads(completed.stdout), completed.stderr


def _message(
    *, api: str = "openai-completions", response_id: str = "reply-1"
) -> dict[str, Any]:
    return {
        "type": "message_end",
        "message": {
            "role": "assistant",
            "provider": "test-provider",
            "api": api,
            "model": "test-model",
            "responseId": response_id,
            "content": [{"type": "text", "text": "private response"}],
            "usage": {
                "input": 100,
                "output": 20,
                "cacheRead": 30,
                "cacheWrite": 0,
                "totalTokens": 150,
                "cost": {"total": 0.25},
            },
        },
    }


def _raw(data: Any, *, api: str = "openai-completions") -> dict[str, Any]:
    return {
        "type": "provider_stream_event",
        "provider": "test-provider",
        "api": api,
        "model": "test-model",
        "data": data,
    }


def _usage(tokens: Any, response_id: str = "reply-1") -> dict[str, Any]:
    return {
        "id": response_id,
        "usage": {"completion_tokens_details": {"reasoning_tokens": tokens}},
        "choices": [{"delta": {"content": "private streamed text"}}],
    }


@pytest.mark.parametrize(
    ("api", "data"),
    [
        ("openai-completions", _usage(7)),
        (
            "openai-completions",
            {"id": "reply-1", "usage": {"reasoning_tokens": 7}},
        ),
        (
            "openai-responses",
            {
                "type": "response.completed",
                "response": {
                    "id": "reply-1",
                    "usage": {"output_tokens_details": {"reasoning_tokens": 7}},
                },
            },
        ),
        (
            "openai-codex-responses",
            {
                "response": {
                    "id": "reply-1",
                    "usage": {"output_tokens_details": {"reasoning_tokens": 7}},
                }
            },
        ),
        (
            "azure-openai-responses",
            {
                "response": {
                    "id": "reply-1",
                    "usage": {"output_tokens_details": {"reasoning_tokens": 7}},
                }
            },
        ),
        (
            "google-generative-ai",
            {
                "responseId": "reply-1",
                "usageMetadata": {"thoughtsTokenCount": 7},
            },
        ),
        ("google-vertex", {"usageMetadata": {"thoughtsTokenCount": 7}}),
    ],
)
def test_provider_counts_are_persistable_without_changing_totals(
    node: str, tmp_path: Path, api: str, data: dict[str, Any]
) -> None:
    path = tmp_path / "usage.jsonl"
    event = _message(api=api)
    original = event["message"]["usage"].copy()
    messages, _ = _run(node, path, [_raw(data, api=api), event])
    assert messages[0]["usage"] == {**original, "reasoning": 7}
    saved = json.loads(path.read_text())
    assert saved["reasoning_output_tokens"] == 7
    assert saved["provider_reasoning_output_tokens"] == 7
    assert saved["reasoning_source"] == "provider"
    assert saved["output_tokens"] == 20
    assert saved["total_tokens"] == 150
    assert saved["estimated_cost"] == 0.25
    assert saved["session_id"] == "native-session"
    assert "private" not in path.read_text()
    assert "choices" not in path.read_text()


def test_stream_snapshots_and_retries_are_not_summed(
    node: str, tmp_path: Path
) -> None:
    path = tmp_path / "usage.jsonl"
    messages, _ = _run(
        node,
        path,
        [
            _raw(_usage(3)),
            _raw(_usage(7)),
            _raw(_usage(7)),
            _raw(_usage(900, "failed-retry")),
            _message(),
            {"type": "turn_start"},
            _message(response_id="next-reply"),
        ],
    )
    assert messages[0]["usage"]["reasoning"] == 7
    assert "reasoning" not in messages[1]["usage"]
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    assert rows[1]["reasoning_output_tokens"] is None
    assert rows[1]["reasoning_source"] == "unavailable"


def test_response_ids_keep_interleaved_calls_separate(
    node: str, tmp_path: Path
) -> None:
    messages, _ = _run(
        node,
        tmp_path / "usage.jsonl",
        [
            _raw(_usage(7)),
            _raw(_usage(11, "other-reply")),
            _message(),
            _message(response_id="other-reply"),
        ],
    )
    assert [m["usage"]["reasoning"] for m in messages] == [7, 11]


@pytest.mark.parametrize("tokens", [None, -1, 1.5, "7", True, {}, []])
def test_invalid_counts_do_not_replace_native_usage(
    node: str, tmp_path: Path, tokens: Any
) -> None:
    path = tmp_path / "usage.jsonl"
    event = _message()
    event["message"]["usage"]["reasoning"] = 4
    messages, _ = _run(node, path, [_raw(_usage(tokens)), event])
    assert messages[0]["usage"]["reasoning"] == 4
    saved = json.loads(path.read_text())
    assert saved["reasoning_output_tokens"] == 4
    assert saved["provider_reasoning_output_tokens"] is None
    assert saved["reasoning_source"] == "pi"


def test_explicit_zero_is_distinct_from_unavailable(
    node: str, tmp_path: Path
) -> None:
    path = tmp_path / "usage.jsonl"
    unknown = _message(response_id="unknown")
    unknown["message"]["usage"]["reasoning"] = 0
    _run(
        node,
        path,
        [
            _raw(_usage(0)),
            _message(),
            {"type": "turn_start"},
            unknown,
        ],
    )
    explicit, unavailable = [
        json.loads(line) for line in path.read_text().splitlines()
    ]
    assert explicit["provider_reasoning_output_tokens"] == 0
    assert unavailable["provider_reasoning_output_tokens"] is None
    assert unavailable["reasoning_output_tokens"] == 0


def test_session_restart_does_not_replay_telemetry(
    node: str, tmp_path: Path
) -> None:
    path = tmp_path / "usage.jsonl"
    for _ in range(2):
        _run(
            node,
            path,
            [
                {"type": "session_start"},
                _raw(_usage(7)),
                _message(),
            ],
        )
    assert len(path.read_text().splitlines()) == 2


def test_artifact_write_failure_is_nonfatal_and_private(
    node: str, tmp_path: Path
) -> None:
    messages, stderr = _run(node, tmp_path, [_raw(_usage(7)), _message()])
    assert messages[0]["usage"]["reasoning"] == 7
    assert "could not be written" in stderr
    assert "private" not in stderr
