"""Validate the Jev checkpoint gate against real checkpoint outcomes.

The gate should flag checkpoints whose code is broken, so a harness can skip
review on the rest. This script asks the gate questions about every labeled
checkpoint in outputs/, then measures how well the answers separate broken
checkpoints from working ones on problems the fitted policy never saw.

Problems are split once into dev and test by a hash of their name. Iterate on
questions with the dev split; run the test split only to confirm a final
question set.

Usage:
    uv run python scripts/jev_gate_eval.py build
    uv run python scripts/jev_gate_eval.py ask --split dev [--limit 200]
    uv run python scripts/jev_gate_eval.py evaluate --split dev
    uv run python scripts/jev_gate_eval.py run --split dev   # all three
"""

from __future__ import annotations

import asyncio
import gzip
import hashlib
import random
from collections import defaultdict
from pathlib import Path
from typing import Annotated

import numpy as np
import pandas as pd
import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.progress import Progress
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold

from slop_code.jev import GatePolicy
from slop_code.jev import JevClient
from slop_code.jev import load_questions
from slop_code.jev.gate import code_features
from slop_code.jev.gate import jev_features
from slop_code.jev.records import CheckpointRecord
from slop_code.jev.records import iter_records

app = typer.Typer(add_completion=False)
console = Console()

DEFAULT_WORKDIR = Path("analysis/jev_gate")
DEFAULT_QUESTIONS = Path("configs/jev/gate_questions.yaml")
TEST_BUCKETS = 4  # one in four problems is held out for test
REVIEW_RATES = (0.3, 0.5, 0.7)
LABEL_COLUMNS = ["core_pass_rate", "strict_pass_rate", "isolated_pass_rate"]
META_COLUMNS = [
    "record_id",
    "model",
    "harness",
    "thinking",
    "problem",
    "checkpoint",
]

WorkdirOpt = Annotated[
    Path, typer.Option(help="Where records, cache and reports go")
]
QuestionsOpt = Annotated[Path, typer.Option(help="Gate question YAML")]
SplitOpt = Annotated[str, typer.Option(help="dev, test or all")]


def split_of(problem: str) -> str:
    bucket = (
        int(hashlib.sha256(problem.encode()).hexdigest(), 16) % TEST_BUCKETS
    )
    return "test" if bucket == 0 else "dev"


def records_path(workdir: Path) -> Path:
    return workdir / "records.jsonl.gz"


def load_records(workdir: Path, split: str) -> list[CheckpointRecord]:
    path = records_path(workdir)
    if not path.exists():
        raise typer.BadParameter(f"{path} is missing; run `build` first")
    with gzip.open(path, "rt") as f:
        records = [CheckpointRecord.from_json(line) for line in f]
    if split == "all":
        return records
    return [r for r in records if split_of(r.problem) == split]


def sample(records: list[CheckpointRecord], limit: int | None, seed: int):
    """Take up to `limit` records, spread evenly across problems."""
    if not limit or limit >= len(records):
        return records
    by_problem: dict[str, list[CheckpointRecord]] = defaultdict(list)
    for record in records:
        by_problem[record.problem].append(record)
    rng = random.Random(seed)  # noqa: S311 - sampling, not security
    for group in by_problem.values():
        rng.shuffle(group)
    chosen: list[CheckpointRecord] = []
    while len(chosen) < limit:
        for group in by_problem.values():
            if group and len(chosen) < limit:
                chosen.append(group.pop())
    return chosen


@app.command()
def build(
    outputs_dir: Annotated[Path, typer.Option()] = Path("outputs"),
    workdir: WorkdirOpt = DEFAULT_WORKDIR,
) -> None:
    """Extract labeled checkpoints from outputs/ into one records file."""
    workdir.mkdir(parents=True, exist_ok=True)
    count = 0
    splits: dict[str, set[str]] = defaultdict(set)
    with gzip.open(records_path(workdir), "wt") as f:
        for record in iter_records(outputs_dir):
            f.write(record.to_json() + "\n")
            splits[split_of(record.problem)].add(record.problem)
            count += 1
    console.print(f"{count} checkpoints -> {records_path(workdir)}")
    for name in ("dev", "test"):
        console.print(
            f"{name}: {len(splits[name])} problems {sorted(splits[name])}"
        )


async def _ask_all(records, questions, client: JevClient) -> list[dict]:
    rows: list[dict] = []
    with Progress(console=console) as progress:
        task = progress.add_task("asking Jev", total=len(records))

        async def one(record: CheckpointRecord) -> None:
            gate_input = record.gate_input()
            try:
                features = await jev_features(client, gate_input, questions)
            except Exception as exc:  # noqa: BLE001 - report and continue
                console.print(f"[red]{record.record_id}: {exc}")
                features = {}
            rows.append(
                {
                    **{
                        c: getattr(record, c)
                        for c in META_COLUMNS + LABEL_COLUMNS
                    },
                    **code_features(gate_input),
                    **features,
                }
            )
            progress.advance(task)

        await asyncio.gather(*(one(r) for r in records))
    return rows


@app.command()
def ask(
    workdir: WorkdirOpt = DEFAULT_WORKDIR,
    questions_path: QuestionsOpt = DEFAULT_QUESTIONS,
    split: SplitOpt = "dev",
    limit: Annotated[int | None, typer.Option(help="Sample size")] = None,
    seed: int = 0,
    concurrency: int = 8,
    long_context: bool = False,  # noqa: FBT001, FBT002 - typer flag
) -> None:
    """Ask the gate questions about each checkpoint and save the features."""
    load_dotenv(Path(".env"))
    questions = load_questions(questions_path)
    records = sample(load_records(workdir, split), limit, seed)
    client = JevClient(
        cache_path=workdir / "answers_cache.jsonl",
        max_concurrency=concurrency,
        long_context=long_context,
    )

    async def main() -> list[dict]:
        async with client:
            return await _ask_all(records, questions, client)

    rows = asyncio.run(main())
    out = features_path(workdir, questions.version, split)
    pd.DataFrame(rows).sort_values("record_id").to_csv(out, index=False)
    usage = client.usage
    console.print(
        f"{len(rows)} checkpoints -> {out}\n"
        f"{usage.requests} requests, {usage.cached_answers} cached answers, "
        f"{usage.input_tokens:,} input tokens, ${usage.cost:.4f}"
    )


def features_path(workdir: Path, version: str, split: str) -> Path:
    return workdir / f"features_{version}_{split}.csv"


def within_group_auc(df: pd.DataFrame, score: str, label: str) -> float:
    """AUROC over pairs from the same problem and checkpoint.

    This removes problem difficulty, which spec-only features can learn, and
    asks whether the score tells a broken attempt from a working attempt at
    the same task.
    """
    concordant = 0.0
    pairs = 0
    for _, group in df.groupby(["problem", "checkpoint"]):
        pos = group.loc[group[label] == 1, score].to_numpy()
        neg = group.loc[group[label] == 0, score].to_numpy()
        if len(pos) == 0 or len(neg) == 0:
            continue
        diff = pos[:, None] - neg[None, :]
        concordant += (diff > 0).sum() + 0.5 * (diff == 0).sum()
        pairs += diff.size
    return concordant / pairs if pairs else float("nan")


def _fit(
    x: pd.DataFrame, y: np.ndarray
) -> tuple[LogisticRegression, pd.Series, pd.Series]:
    means = x.mean()
    scales = x.std().replace(0, 1.0).fillna(1.0)
    model = LogisticRegression(C=0.5, max_iter=2000)
    model.fit(((x - means) / scales).to_numpy(), y)
    return model, means, scales


def out_of_fold(df: pd.DataFrame, cols: list[str], label: str) -> np.ndarray:
    """Scores where each problem is scored by a model fit without it.

    Scores omit the intercept. Fold intercepts track each fold's broken
    share, which swings widely by problem, and would scramble the pooled
    ranking even when every fold ranks its own checkpoints well.
    """
    folds = min(5, df["problem"].nunique())
    preds = np.full(len(df), np.nan)
    for train, test in GroupKFold(n_splits=folds).split(
        df, groups=df["problem"]
    ):
        tr = df.iloc[train]
        if tr[label].nunique() < 2:
            continue
        model, means, scales = _fit(tr[cols], tr[label].to_numpy())
        x = (df.iloc[test][cols] - means) / scales
        preds[test] = x.to_numpy() @ model.coef_[0]
    return preds


def per_problem_auc(df: pd.DataFrame, score: str, label: str) -> float:
    """Mean AUROC over problems that have both broken and working checkpoints."""
    aucs = [
        roc_auc_score(g[label], g[score])
        for _, g in df.groupby("problem")
        if g[label].nunique() == 2
    ]
    return float(np.mean(aucs)) if aucs else float("nan")


def gate_table(df: pd.DataFrame, score: str, label: str) -> list[dict]:
    """What happens if review runs only on the highest-scored checkpoints."""
    rows = []
    broken = df[label].sum()
    for rate in REVIEW_RATES:
        cut = df[score].quantile(1 - rate)
        flagged = df[score] >= cut
        skipped = df[~flagged]
        rows.append(
            {
                "review_rate": rate,
                "broken_caught": df.loc[flagged, label].sum() / broken
                if broken
                else np.nan,
                "broken_among_skipped": skipped[label].mean()
                if len(skipped)
                else np.nan,
            }
        )
    return rows


def _auc(y: pd.Series, s: pd.Series) -> float:
    mask = s.notna()
    if y[mask].nunique() < 2:
        return float("nan")
    return roc_auc_score(y[mask], s[mask])


def _auc_row(df: pd.DataFrame, score: str, name: str) -> str:
    return (
        f"| {name} | {_auc(df['broken'], df[score]):.3f} "
        f"| {per_problem_auc(df, score, 'broken'):.3f} "
        f"| {within_group_auc(df, score, 'broken'):.3f} |"
    )


@app.command()
def evaluate(
    workdir: WorkdirOpt = DEFAULT_WORKDIR,
    questions_path: QuestionsOpt = DEFAULT_QUESTIONS,
    split: SplitOpt = "dev",
    label: Annotated[str, typer.Option(help="core or strict")] = "core",
    strict_threshold: float = 0.9,
    target_recall: Annotated[
        float,
        typer.Option(help="Share of broken checkpoints the policy must flag"),
    ] = 0.9,
    policy_features: Annotated[
        str, typer.Option(help="code only, jev only, or code + jev")
    ] = "jev only",
) -> None:
    """Score each question and the fitted policy; write a report and policy."""
    version = load_questions(questions_path).version
    df = pd.read_csv(features_path(workdir, version, split))
    if label == "core":
        df["broken"] = (df["core_pass_rate"] < 1.0).astype(int)
        label_text = "core pass rate below 100%"
    else:
        df["broken"] = (df["strict_pass_rate"] < strict_threshold).astype(int)
        label_text = f"strict pass rate below {strict_threshold:.0%}"

    jev_cols = [c for c in df.columns if c.startswith("jev.")]
    code_cols = [
        "log_spec_chars",
        "log_diff_chars",
        "checkpoint_index",
        "has_commands",
        "n_commands",
        "n_failed_commands",
    ]
    df = df.dropna(subset=jev_cols).reset_index(drop=True)

    lines = [
        f"# Jev gate evaluation: questions {version}, {split} split",
        "",
        f"- Checkpoints: {len(df)} across {df['problem'].nunique()} problems",
        f"- Broken means {label_text}. Broken share: {df['broken'].mean():.1%}",
        "- AUROC: 0.5 is chance, 1.0 is perfect. Below 0.5 means the "
        "feature points the other way, which the policy can still use.",
        "- Per-problem AUROC averages AUROC within each problem. Within-task "
        "AUROC compares attempts at the same problem and checkpoint. Both "
        "ignore how hard a task is, which is what a gate must see past.",
        "",
        "## Single features",
        "",
        "| Feature | AUROC | Per-problem AUROC | Within-task AUROC |",
        "|---|---|---|---|",
    ]
    for col in jev_cols + code_cols:
        lines.append(_auc_row(df, col, col))

    sets = {
        "code only": code_cols,
        "jev only": jev_cols,
        "code + jev": code_cols + jev_cols,
    }
    lines += [
        "",
        "## Fitted policies (scored on held-out problems)",
        "",
        "| Features | AUROC | Per-problem AUROC | Within-task AUROC |",
        "|---|---|---|---|",
    ]
    for name, cols in sets.items():
        df[f"oof.{name}"] = out_of_fold(df, cols, "broken")
        lines.append(_auc_row(df, f"oof.{name}", name))

    best = f"oof.{policy_features}"
    lines += [
        "",
        f"## Gate trade-off ({policy_features} policy)",
        "",
        "| Review rate | Broken checkpoints caught | Broken among skipped |",
        "|---|---|---|",
    ]
    for row in gate_table(df, best, "broken"):
        lines.append(
            f"| {row['review_rate']:.0%} | {row['broken_caught']:.1%} "
            f"| {row['broken_among_skipped']:.1%} |"
        )

    lines += [
        "",
        f"## By harness ({policy_features} policy)",
        "",
        "| Harness | Checkpoints | Broken share | AUROC |",
        "|---|---|---|---|",
    ]
    for harness, group in df.groupby("harness"):
        lines.append(
            f"| {harness} | {len(group)} | {group['broken'].mean():.1%} "
            f"| {_auc(group['broken'], group[best]):.3f} |"
        )

    # Threshold that flags at least `target_recall` of broken checkpoints.

    broken_scores = np.sort(df.loc[df["broken"] == 1, best].dropna().to_numpy())
    index = int(np.floor((1 - target_recall) * len(broken_scores)))
    score_cut = float(broken_scores[min(index, len(broken_scores) - 1)])
    review_rate = float((df[best] >= score_cut).mean())

    # The cut is on intercept-free scores; the final model's intercept
    # converts it to the probability GatePolicy compares against.

    cols = sets[policy_features]
    model, means, scales = _fit(df[cols], df["broken"].to_numpy())
    threshold = float(1 / (1 + np.exp(-(model.intercept_[0] + score_cut))))
    policy = GatePolicy(
        question_version=version,
        intercept=float(model.intercept_[0]),
        coefficients=dict(zip(cols, map(float, model.coef_[0]), strict=True)),
        means={c: float(means[c]) for c in cols},
        scales={c: float(scales[c]) for c in cols},
        threshold=threshold,
        meta={
            "label": label_text,
            "split": split,
            "checkpoints": len(df),
            "target_recall": target_recall,
            "oof_review_rate": review_rate,
        },
    )
    policy_path = workdir / f"policy_{version}.json"
    policy.save(policy_path)
    lines += [
        "",
        "## Policy",
        "",
        f"At threshold {threshold:.3f}, the policy flags {target_recall:.0%} of broken "
        f"checkpoints and sends {review_rate:.0%} of all checkpoints to review "
        f"(out-of-fold). Saved to `{policy_path}`.",
        "",
        "| Feature | Weight (standardized) |",
        "|---|---|",
    ]
    for name, weight in sorted(
        policy.coefficients.items(), key=lambda kv: -abs(kv[1])
    ):
        lines.append(f"| {name} | {weight:+.3f} |")

    report = workdir / f"report_{version}_{split}.md"
    report.write_text("\n".join(lines) + "\n")
    df.to_csv(workdir / f"scored_{version}_{split}.csv", index=False)
    console.print("\n".join(lines))
    console.print(f"\nReport: {report}")


@app.command()
def run(
    workdir: WorkdirOpt = DEFAULT_WORKDIR,
    questions_path: QuestionsOpt = DEFAULT_QUESTIONS,
    split: SplitOpt = "dev",
    limit: Annotated[int | None, typer.Option()] = None,
    concurrency: int = 8,
    label: str = "core",
) -> None:
    """Build records if missing, ask, then evaluate."""
    if not records_path(workdir).exists():
        build(workdir=workdir)
    ask(
        workdir=workdir,
        questions_path=questions_path,
        split=split,
        limit=limit,
        concurrency=concurrency,
    )
    evaluate(
        workdir=workdir, questions_path=questions_path, split=split, label=label
    )


if __name__ == "__main__":
    app()
