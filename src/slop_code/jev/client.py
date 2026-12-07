"""Cached, cost-tracked async client for Jev."""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
from collections.abc import Mapping
from dataclasses import dataclass
from dataclasses import field
from pathlib import Path
from typing import Any

from typesafe_sdk import AsyncTypeSafeClient
from typesafe_sdk import Noul
from typesafe_sdk import Score

DEFAULT_MODEL = "jev-1.14.0"

# USD per input token. Output tokens are free.

PRICE_PER_INPUT_TOKEN = 0.042 / 1_000_000

LONG_CONTEXT_HEADER = {"TypeSafe-Danger-Zone-Long-Context": "true"}

Question = Noul | Score


@dataclass
class JevUsage:
    requests: int = 0
    cached_answers: int = 0
    input_tokens: int = 0

    @property
    def cost(self) -> float:
        return self.input_tokens * PRICE_PER_INPUT_TOKEN


@dataclass
class JevClient:
    """Ask Jev questions about a state, caching each answer on disk.

    Answers are cached per (model, state, question), so editing one question
    only re-asks that question. Uncached questions for a state go out in a
    single request, which ingests the state once.
    """

    model: str = DEFAULT_MODEL
    cache_path: Path | None = None
    max_concurrency: int = 8
    long_context: bool = False
    api_key: str | None = None
    usage: JevUsage = field(default_factory=JevUsage)

    def __post_init__(self) -> None:
        self._cache: dict[str, dict[str, Any]] = {}
        self._semaphore = asyncio.Semaphore(self.max_concurrency)
        self._client: AsyncTypeSafeClient | None = None
        if self.cache_path and self.cache_path.exists():
            with self.cache_path.open() as f:
                for line in f:
                    entry = json.loads(line)
                    self._cache[entry["key"]] = entry["answer"]

    async def __aenter__(self) -> JevClient:
        headers = LONG_CONTEXT_HEADER if self.long_context else None
        self._client = AsyncTypeSafeClient(
            api_key=self.api_key or os.environ.get("TYPESAFE_API_KEY"),
            model=self.model,
            headers=headers,
        )
        await self._client.__aenter__()
        return self

    async def __aexit__(self, *exc: object) -> None:
        if self._client is not None:
            await self._client.__aexit__(*exc)
            self._client = None

    def cache_key(self, state: Any, question: Question) -> str:
        payload = json.dumps(
            [self.model, state, question.model_dump(mode="json")],
            sort_keys=True,
            default=str,
        )
        return hashlib.sha256(payload.encode()).hexdigest()

    async def ask(
        self, state: Any, questions: Mapping[str, Question]
    ) -> dict[str, dict[str, Any]]:
        """Return each question's answer as a plain dict."""
        keys = {qid: self.cache_key(state, q) for qid, q in questions.items()}
        answers = {
            qid: self._cache[key]
            for qid, key in keys.items()
            if key in self._cache
        }
        self.usage.cached_answers += len(answers)

        pending = {qid: q for qid, q in questions.items() if qid not in answers}
        if pending:
            fresh = await self._request(state, pending)
            for qid, answer in fresh.items():
                self._store(keys[qid], answer)
            answers.update(fresh)
        return answers

    async def _request(
        self, state: Any, questions: Mapping[str, Question]
    ) -> dict[str, dict[str, Any]]:
        if self._client is None:
            raise RuntimeError("JevClient must be used as an async context")
        async with self._semaphore:
            response = await self._client.system_one(state, dict(questions))
        self.usage.requests += 1
        self.usage.input_tokens += response.usage.input_tokens
        return {
            qid: answer.model_dump(mode="json")
            for qid, answer in response.answers.items()
        }

    def _store(self, key: str, answer: dict[str, Any]) -> None:
        self._cache[key] = answer
        if self.cache_path is None:
            return
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        with self.cache_path.open("a") as f:
            f.write(json.dumps({"key": key, "answer": answer}) + "\n")


def answer_value(answer: Mapping[str, Any]) -> float:
    """Reduce an answer to one number in [0, 1].

    A Noul gives its yes probability. A Score gives its expected level
    divided by the top level.
    """
    if answer["type"] == "noul":
        return float(answer["noul"])
    if answer["type"] == "score":
        top = max(int(level) for level in answer["legend"])
        return float(answer["score"]) / top if top else 0.0
    raise ValueError(f"Unsupported answer type: {answer['type']}")
