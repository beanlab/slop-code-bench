"""Optional real PI smoke test against an in-process, usage-reporting API."""

from __future__ import annotations

import json
import os
import subprocess
import threading
from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest

from slop_code.agent_runner.agents.myteam import scb_myteam


@pytest.mark.parametrize("first_count", [0, 7])
def test_real_pi_persists_reasoning_and_resume_deltas(
    tmp_path: Path, first_count: int
) -> None:
    binary = os.environ.get("SCB_PI_TEST_BINARY")
    if binary is None:
        pytest.skip("Set SCB_PI_TEST_BINARY to a PI >=1.6.0 executable")
    counts = iter([first_count, 11])

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            pass

        def do_POST(self) -> None:
            self.rfile.read(int(self.headers["Content-Length"]))
            reasoning = next(counts)
            chunk = {
                "id": f"reply-{reasoning}",
                "object": "chat.completion.chunk",
                "model": "telemetry-model",
                "created": 0,
                "choices": [
                    {
                        "index": 0,
                        "delta": {"role": "assistant", "content": "Done"},
                        "finish_reason": None,
                    }
                ],
            }
            final = {
                **chunk,
                "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}],
                "usage": {
                    "prompt_tokens": 100,
                    "completion_tokens": 20,
                    "total_tokens": 120,
                    "prompt_tokens_details": {"cached_tokens": 30},
                    "completion_tokens_details": {
                        "reasoning_tokens": reasoning
                    },
                    # Explicit nested zero must win over a fallback field.
                    "reasoning_tokens": 999,
                },
            }
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for event in (chunk, final):
                self.wfile.write(f"data: {json.dumps(event)}\n\n".encode())
            self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        agent_dir = tmp_path / "agent"
        agent_dir.mkdir()
        (agent_dir / "models.json").write_text(
            json.dumps(
                {
                    "providers": {
                        "telemetry-test": {
                            "baseUrl": f"http://127.0.0.1:{server.server_port}/v1",
                            "api": "openai-completions",
                            "apiKey": "fake-key",
                            "models": [
                                {
                                    "id": "telemetry-model",
                                    "name": "Telemetry fixture",
                                    "reasoning": True,
                                    "input": ["text"],
                                    "contextWindow": 128000,
                                    "maxTokens": 4096,
                                    "cost": {
                                        "input": 1,
                                        "output": 2,
                                        "cacheRead": 0.1,
                                        "cacheWrite": 0,
                                    },
                                }
                            ],
                        }
                    },
                }
            )
        )
        env = {
            **os.environ,
            "HOME": str(tmp_path),
            "PI_CODING_AGENT_DIR": str(agent_dir),
        }
        native: Path | None = None
        results = []
        telemetry = []
        previous = []
        for index in range(2):
            sessions = tmp_path / f"sessions-{index}"
            sidecar = tmp_path / f"usage-{index}.jsonl"
            command = [
                binary,
                "--print",
                "--mode",
                "json",
                "--no-extensions",
                "--no-skills",
                "--no-prompt-templates",
                "--provider",
                "telemetry-test",
                "--model",
                "telemetry-model",
                "--thinking",
                "high",
                "--session-dir",
                str(sessions),
                "--extension",
                str(Path(scb_myteam.__file__).with_name("usage_telemetry.ts")),
                "--scb-usage-telemetry",
                str(sidecar),
            ]
            if native is not None:
                command.extend(["--session", str(native)])
            command.append("Reply briefly without using tools.")
            completed = subprocess.run(  # noqa: S603
                command,
                cwd=tmp_path,
                env=env,
                text=True,
                capture_output=True,
                timeout=30,
                check=False,
            )
            assert completed.returncode == 0, completed.stderr
            if native is None:
                (native,) = sessions.glob("*.jsonl")
            entries = [
                json.loads(line) for line in native.read_text().splitlines()
            ]
            messages = [
                entry["message"]
                for entry in entries
                if entry.get("message", {}).get("role") == "assistant"
            ]
            # Same cumulative shape read by myteam's pinned native-session parser.
            result = {
                "session_id": entries[0]["id"],
                "usage": [
                    {
                        "model": "telemetry-model",
                        "output_tokens": sum(
                            m["usage"]["output"] for m in messages
                        ),
                        "reasoning_output_tokens": sum(
                            m["usage"]["reasoning"] for m in messages
                        ),
                        "estimated_cost": sum(
                            m["usage"]["cost"]["total"] for m in messages
                        ),
                    }
                ],
            }
            delta = scb_myteam._usage_delta(result, previous, "pi")
            previous.append({"agent": "pi", "result": result})
            results.append(delta[0])
            telemetry.append(
                [json.loads(line) for line in sidecar.read_text().splitlines()]
            )
        assert [r["reasoning_output_tokens"] for r in results] == [
            first_count,
            11,
        ]
        assert [r["output_tokens"] for r in results] == [20, 20]
        assert [len(rows) for rows in telemetry] == [1, 1]
        assert [
            rows[0]["provider_reasoning_output_tokens"] for rows in telemetry
        ] == [first_count, 11]
        assert all(
            rows[0]["reasoning_source"] == "provider" for rows in telemetry
        )
        # Cost is still based on 70 uncached input + 30 cached + 20 output.
        assert [r["estimated_cost"] for r in results] == pytest.approx(
            [0.000113] * 2
        )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
