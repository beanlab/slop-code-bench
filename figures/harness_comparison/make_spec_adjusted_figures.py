"""Completion figures re-scored without tests that the spec does not support.

Each rule below names tests that fail because the spec never states what
they check (see analysis/repeated_failures.md, sections 2 and 3). An
excluded test leaves both the passed count and the total in every run,
whether that run passed it or failed it, and in every later checkpoint
where it reruns as a regression test.

Adjusted completion = (passed - excluded passed) / (total - excluded total).
With no exclusions this reproduces strict_pass_rate exactly.

    uv run python figures/harness_comparison/make_spec_adjusted_figures.py
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_figures as mf  # noqa: E402

ADJ = "strict_pass_rate_spec_adjusted"


@dataclass(frozen=True)
class Rule:
    """Tests in `file` excluded by exact name, name regex, or failure signature.

    A signature rule excludes a test when most of its runs fail with that
    signature. The resulting set is the same for every run.
    """

    problem: str
    file: str
    reason: str
    names: tuple[str, ...] = ()
    pattern: str | None = None
    signature: str | None = None


RULES = [
    Rule("dag_execution", "test_checkpoint_1.py",
         "clean_cwd wipes results.txt that the worked example later reads",
         names=("test_basic",)),
    Rule("dag_execution", "test_checkpoint_1.py",
         "recorded `output` of a nested task is never defined",
         names=("test_working_dirs",)),
    Rule("eve_market_tools", "test_checkpoint_1.py",
         "`total_value` unit (billions) is never stated",
         names=("test_tritanium", "test_domain_vargur")),
    Rule("eve_market_tools", "test_checkpoint_1.py",
         "outlier boundary is never stated",
         names=("test_get_market_stats",)),
    Rule("eve_route_planner", "test_checkpoint_3.py",
         "LOAD line never says which ISK amount to print",
         names=("test_core_cases[basic]", "test_hidden_cases[blockade_runner]")),
    Rule("meshctl", "test_checkpoint_1.py",
         "exit code for a missing mesh is never stated",
         names=("test_delete_existing",)),
    Rule("mocked_http", "test_checkpoint_5.py",
         "admin POST body format (YAML) is never stated",
         signature=r"assert 400 == 20\d"),
    Rule("mocked_http", "test_checkpoint_6.py",
         "omctl must be omctl.py beside the entrypoint",
         pattern=r"^test_omctl_"),
    Rule("mocked_http", "test_checkpoint_7.py",
         "tests inject fake kafka-python and pika modules the spec never names",
         pattern=r"^test_(kafka|amqp)_"),
    Rule("pwd_manager", r"test_checkpoint_\d\.py",
         "tests wait for a `(s)earch`-style menu the spec never prescribes",
         signature=r"Timed out waiting for pattern '\\\\\(\[a-z\]"),
    Rule("sith", "test_checkpoint_4.py",
         "search output key `results` is never named",
         pattern=r"^test_search_"),
    Rule("sith", "test_checkpoint_6.py",
         "env output key `environments` is never named",
         pattern=r"^test_env_(list|find_virtualenvs)"),
    Rule("xjq", r"test_checkpoint_[245]\.py",
         "--text-all joins text per matched element, which the spec never states",
         names=(
             "test_text_all_with_multiple_elements_joins_with_newlines",
             "test_text_all_deeply_nested_with_whitespace",
             "test_css_text_all_with_multiple_elements_joins_with_newlines",
             "test_first_with_text_all",
             "test_css_text_all_first_match_only",
         )),
]


def report_path(row: pd.Series) -> Path:
    return Path(row["run_dir"]) / row["problem"] / row["checkpoint"] / "evaluation" / "report.json"


def split_nodeid(nodeid: str) -> tuple[str, str]:
    path, _, name = nodeid.partition("::")
    return Path(path).name, name


def failure_text(test: dict) -> str:
    return "".join(test.get(k, {}).get("longrepr", "") for k in ("setup", "call"))


def resolve_rules(reports: dict[Path, list[dict]], problem_of: dict[Path, str]) -> dict:
    """Map each problem to its excluded "file::name" ids and the rule behind each."""
    seen: dict[str, Counter] = defaultdict(Counter)
    hit: dict[str, dict[int, Counter]] = defaultdict(lambda: defaultdict(Counter))
    for path, tests in reports.items():
        problem = problem_of[path]
        for t in tests:
            file, name = split_nodeid(t["nodeid"])
            key = f"{file}::{name}"
            seen[problem][key] += 1
            if t["outcome"] == "passed":
                continue
            text = failure_text(t)
            for i, rule in enumerate(RULES):
                if rule.problem == problem and rule.signature and re.search(rule.signature, text):
                    hit[problem][i][key] += 1

    excluded: dict[str, dict[str, int]] = defaultdict(dict)
    for problem, keys in seen.items():
        for key in keys:
            file, name = key.split("::", 1)
            for i, rule in enumerate(RULES):
                if rule.problem != problem or not re.fullmatch(rule.file, file):
                    continue
                if (
                    name in rule.names
                    or (rule.pattern and re.search(rule.pattern, name))
                    or (rule.signature and hit[problem][i][key] * 2 > keys[key])
                ):
                    excluded[problem][key] = i
                    break
    return excluded


def adjust(ck: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    paths = {i: report_path(r) for i, r in ck.iterrows()}
    reports = {p: json.loads(p.read_text())["tests"] for p in set(paths.values()) if p.exists()}
    problem_of = {paths[i]: ck.at[i, "problem"] for i in paths}
    excluded = resolve_rules(reports, problem_of)

    adj = []
    for i, r in ck.iterrows():
        tests = reports.get(paths[i])
        if tests is None or pd.isna(r["strict_pass_rate"]):
            adj.append(r["strict_pass_rate"])
            continue
        drop = excluded.get(r["problem"], {})
        out = [t for t in tests if "::".join(split_nodeid(t["nodeid"])) in drop]
        total = r["total_tests"] - len(out)
        passed = r["passed_tests"] - sum(t["outcome"] == "passed" for t in out)
        adj.append(passed / total if total > 0 else float("nan"))
    ck = ck.copy()
    ck[ADJ] = adj
    return ck, excluded


def main() -> None:
    ck, _ = mf.load_checkpoints()
    ck, excluded = adjust(ck)

    # A checkpoint whose every test is excluded drops out of the adjusted mean.
    # A checkpoint with no evaluation keeps its 0%, as in the original figures.
    no_eval = ck["strict_pass_rate"].isna()
    agg = mf.aggregate(ck.assign(**{ADJ: ck[ADJ].where(~no_eval, 0.0)}))

    harnesses = [h for h in mf.HARNESSES if h in set(agg["harness"])]
    n_tests = sum(len(v) for v in excluded.values())
    n_problems = sum(1 for p in mf.PROBLEMS if excluded.get(p))
    subtitle = (
        f"Faded markers show the original score. Arrows point to the score after excluding "
        f"{n_tests} tests the spec does not support."
    )
    footnote = (
        "\nExcluded tests leave every run, passed or failed (rules in "
        "make_spec_adjusted_figures.py)."
    )
    mf.summary_figure(
        agg, harnesses, col=ADJ, before_col="strict_pass_rate",
        name="summary_completion_vs_cost_spec_adjusted",
        subtitle_extra=subtitle, footnote_extra=footnote,
    )
    mf.metric_figure(
        # One panel per harness keeps the arrows readable.
        agg, "completion", harnesses, facet_by_harness=True,
        col=ADJ, before_col="strict_pass_rate",
        name="completion_vs_cost_spec_adjusted",
        subtitle=(
            f"Faded markers show the original score; arrows point to the score without {n_tests} "
            f"spec-unsupported tests ({n_problems} of {len(mf.PROBLEMS)} problems affected).\n"
            "Arrows are drawn for shifts of 3 points or more. Rings mark each harness's mean."
        ),
    )

    print(f"excluded tests: {n_tests}")
    for problem in mf.PROBLEMS:
        keys = excluded.get(problem, {})
        by_rule = Counter(keys.values())
        for i, n in sorted(by_rule.items()):
            print(f"  {problem:18} {n:3}  {RULES[i].reason}")
    delta = (
        agg.groupby(["model", "harness"])[["strict_pass_rate", ADJ]].mean().mul(100).round(1)
    )
    delta["change"] = (delta[ADJ] - delta["strict_pass_rate"]).round(1)
    print(delta.to_string())
    per_problem = agg.groupby("problem")[["strict_pass_rate", ADJ]].mean().mul(100).round(1)
    per_problem["change"] = (per_problem[ADJ] - per_problem["strict_pass_rate"]).round(1)
    print(per_problem.to_string())
    if ck[ADJ].isna().any() and not no_eval.all():
        print("checkpoints with every test excluded:", int((ck[ADJ].isna() & ~no_eval).sum()))


if __name__ == "__main__":
    main()
