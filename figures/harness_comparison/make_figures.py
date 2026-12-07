"""Harness comparison figures for SlopCodeBench.

Reads every run under outputs/<model>/<run>/ directly, so rerunning picks up
new runs. Writes PNG (220 dpi) and SVG next to this script, plus the
aggregated tables as CSV.

    uv run python figures/harness_comparison/make_figures.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from matplotlib.lines import Line2D

REPO = Path(__file__).resolve().parents[2]
OUTPUTS = REPO / "outputs"
OUT_DIR = Path(__file__).resolve().parent

MODELS = ["gpt-6-luna", "gpt-6.1-sol"]
THINKING = ["low", "medium"]

# Problems that every main harness ran on both models.
PROBLEMS = [
    "dag_execution",
    "eve_market_tools",
    "eve_route_planner",
    "forge",
    "log_query",
    "meshctl",
    "migrate_configs",
    "mocked_http",
    "pwd_manager",
    "sith",
    "xjq",
]

# Categorical slots 1-3 of the reference palette, which pass the all-pairs
# CVD and normal-vision checks for scatter plots. Harnesses missing here,
# such as codex_workflow, are left out of every figure.
HARNESSES = {
    "codex": ("Codex (single agent)", "#257de0"),
    "triple_triage": ("MyTeam: Triple Triage", "#f47230"),
    "design_implement_review": ("MyTeam: Design-Implement-Review", "#00b894"),
}

# 11 filled shapes, all readable at 8px.
SHAPES = ["o", "s", "^", "v", "D", "P", "X", "*", "p", "h", "<"]

INK = "#191919"
INK_2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
SURFACE = "#ffffff"

METRICS = {
    "completion": dict(
        col="strict_pass_rate",
        label="Completion (%)\nshare of all tests passed, incl. regression",
        title="Completion vs cost",
        pct=True,
        better="higher is better",
        define="Completion = strict pass rate: share of all tests passed (core, functionality, error, regression).",
    ),
    "erosion": dict(
        col="erosion",
        label="Erosion (%)\ncomplexity mass in functions with CC > 10",
        title="Erosion vs cost",
        pct=True,
        better="lower is better",
        define="Erosion (scb-check 0.1.3) = share of cyclomatic-complexity mass (CC x sqrt(SLOC)) held by functions with CC > 10.",
    ),
    "verbosity": dict(
        col="verbosity",
        label="Verbosity (%)\nshare of lines flagged as verbose",
        title="Verbosity vs cost",
        pct=True,
        better="lower is better",
        define="Verbosity (scb-check 0.1.3) = share of lines flagged as cloned code, verbose ast-grep idioms, or trivial wrappers.",
    ),
}


# ---------------------------------------------------------------- loading


def classify_harness(run_dir: Path, cfg: dict) -> str | None:
    agent = cfg.get("agent", {})
    agent_type = str(agent.get("type", ""))
    workflow = Path(agent.get("workflow_dir") or "").name
    prompt = Path(str(cfg.get("prompt_path", ""))).stem
    agent_cfg = Path(str(cfg.get("agent_config_path", ""))).stem

    names = {agent_type, workflow, agent_cfg, run_dir.name}
    if any("codex_workflow" in n.lower() for n in names):
        return "codex_workflow"
    if agent_type == "codex" and prompt == "just-solve":
        return "codex"
    if agent_type == "myteam" and workflow == "Triple_Triage":
        return "triple_triage"
    if agent_type == "myteam" and workflow == "design_implement_review":
        return "design_implement_review"
    return None


def load_checkpoints() -> tuple[pd.DataFrame, list[str]]:
    rows = []
    notes = []
    for cfg_path in sorted(OUTPUTS.glob("*/*/config.yaml")):
        run_dir = cfg_path.parent
        cfg = yaml.safe_load(cfg_path.read_text())
        harness = classify_harness(run_dir, cfg)
        model = cfg.get("model", {}).get("name")
        thinking = cfg.get("thinking")
        if harness not in HARNESSES or model not in MODELS or thinking not in THINKING:
            continue
        results = run_dir / "checkpoint_results.jsonl"
        if not results.exists():
            notes.append(f"no checkpoint_results.jsonl: {run_dir.relative_to(REPO)}")
            continue
        for line in results.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec["problem"] not in PROBLEMS:
                continue
            rows.append(
                dict(
                    run=run_dir.name,
                    run_dir=str(run_dir),
                    harness=harness,
                    model=model,
                    thinking=thinking,
                    problem=rec["problem"],
                    checkpoint=rec["checkpoint"],
                    state=rec.get("state"),
                    cost=rec.get("cost"),
                    strict_pass_rate=rec.get("strict_pass_rate"),
                    passed_tests=rec.get("passed_tests"),
                    total_tests=rec.get("total_tests"),
                    erosion=rec.get("erosion"),
                    verbosity=rec.get("verbosity"),
                )
            )
    return pd.DataFrame(rows), notes


def report_gaps(ck: pd.DataFrame, notes: list[str]) -> list[str]:
    gaps = list(notes)
    key = ["harness", "model", "thinking", "problem", "checkpoint", "state"]
    for col in ["cost", "strict_pass_rate", "erosion", "verbosity"]:
        for _, r in ck[ck[col].isna()][key].iterrows():
            gaps.append(f"missing {col}: " + " / ".join(map(str, r.values)))
    for _, r in ck[ck["cost"] == 0][key].iterrows():
        gaps.append("zero cost: " + " / ".join(map(str, r.values)))
    return gaps


def aggregate(ck: pd.DataFrame) -> pd.DataFrame:
    """One row per (harness, model, thinking, problem).

    A checkpoint with no evaluation counts as 0% completion, because the
    harness did not deliver a tested solution for it.
    """
    ck = ck.copy()
    ck["strict_pass_rate"] = ck["strict_pass_rate"].fillna(0.0)

    # Optional columns, such as an adjusted completion score, average like completion.
    extra = [c for c in ck.columns if c.startswith("strict_pass_rate_")]
    means = {c: (c, "mean") for c in ["strict_pass_rate", *extra, "erosion", "verbosity"]}

    per_run = ck.groupby(
        ["harness", "model", "thinking", "problem", "run"], as_index=False
    ).agg(cost=("cost", "sum"), **means, checkpoints=("checkpoint", "count"))
    return per_run.groupby(
        ["harness", "model", "thinking", "problem"], as_index=False
    ).agg(
        cost=("cost", "mean"),
        **means,
        runs=("run", "nunique"),
        checkpoints=("checkpoints", "sum"),
    )


# ---------------------------------------------------------------- styling


def style_axes(ax: plt.Axes) -> None:
    ax.set_facecolor(SURFACE)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color(AXIS)
        ax.spines[side].set_linewidth(1)
    ax.grid(True, color=GRID, linewidth=1, linestyle="-")
    ax.set_axisbelow(True)
    ax.tick_params(colors=INK_2, labelsize=10, length=0, pad=6)


def dollar(x: float, _pos=None) -> str:
    if x >= 1:
        return f"${x:,.0f}"
    if x >= 0.1:
        return f"${x:.1f}"
    return f"${x:.2f}"


def set_cost_axis(ax: plt.Axes, lo: float, hi: float) -> None:
    ax.set_xscale("log")
    ax.set_xlim(lo / 1.35, hi * 1.35)
    candidates = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50]
    ticks = [t for t in candidates if lo / 1.35 <= t <= hi * 1.35]
    ax.set_xticks(ticks)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(dollar))
    ax.xaxis.set_minor_locator(plt.NullLocator())


def set_pct_axis(ax: plt.Axes, lo: float, hi: float) -> None:
    pad = (hi - lo) * 0.08 or 0.05
    ax.set_ylim(max(0, lo - pad), min(1.03, hi + pad))
    ax.yaxis.set_major_locator(plt.MaxNLocator(6, steps=[1, 2, 2.5, 5, 10]))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v * 100:.0f}%"))


def geo_mean(x: pd.Series) -> float:
    return float(np.exp(np.log(x).mean()))


# ---------------------------------------------------------------- figures


def save(fig: plt.Figure, name: str) -> None:
    for ext, kw in [("png", dict(dpi=220)), ("svg", {})]:
        fig.savefig(OUT_DIR / f"{name}.{ext}", facecolor=SURFACE, **kw)
    plt.close(fig)


def place_labels(fig: plt.Figure, ax: plt.Axes, items: list[dict]) -> None:
    """Place each label at the first candidate offset that overlaps nothing.

    `items` holds dicts with x, y, text, and `obstacles` (data-space boxes
    as (x0, y0, x1, y1)). Overlap is checked in display pixels.
    """
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    to_px = ax.transData.transform
    pad = 4

    def box(x0, y0, x1, y1):
        (a, b), (c, d) = to_px((x0, y0)), to_px((x1, y1))
        return (min(a, c) - pad, min(b, d) - pad, max(a, c) + pad, max(b, d) + pad)

    blocked = [box(*o) for it in items for o in it["obstacles"]]
    frame = ax.get_window_extent(renderer)
    offsets = [
        (14, 10, "left", "bottom"), (14, -10, "left", "top"),
        (-14, 10, "right", "bottom"), (-14, -10, "right", "top"),
        (0, 26, "center", "bottom"), (0, -26, "center", "top"),
        (40, 0, "left", "center"), (-40, 0, "right", "center"),
        (0, 60, "center", "bottom"), (0, -60, "center", "top"),
        (40, 40, "left", "bottom"), (-40, 40, "right", "bottom"),
        (40, -40, "left", "top"), (-40, -40, "right", "top"),
        (0, 95, "center", "bottom"), (0, -95, "center", "top"),
    ]

    def hits(b, others):
        return any(not (b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3])
                   for o in others)

    def overlap(b, others):
        return sum(max(0, min(b[2], o[2]) - max(b[0], o[0]))
                   * max(0, min(b[3], o[3]) - max(b[1], o[1])) for o in others)

    for it in items:
        chosen = None
        best = None
        for dx, dy, ha, va in offsets:
            t = ax.annotate(it["text"], (it["x"], it["y"]), xytext=(dx, dy),
                            textcoords="offset points", ha=ha, va=va,
                            fontsize=10.5, color=INK, linespacing=1.3)
            e = t.get_window_extent(renderer)
            b = (e.x0, e.y0, e.x1, e.y1)
            inside = (e.x0 >= frame.x0 and e.x1 <= frame.x1
                      and e.y0 >= frame.y0 and e.y1 <= frame.y1)
            if inside and not hits(b, blocked):
                chosen = b
                break
            if inside and (best is None or overlap(b, blocked) < best[0]):
                best = (overlap(b, blocked), (dx, dy, ha, va))
            t.remove()
        if chosen is None:
            # Nothing fits cleanly, so take the in-frame spot with the least overlap.
            dx, dy, ha, va = best[1] if best else offsets[0]
            t = ax.annotate(it["text"], (it["x"], it["y"]), xytext=(dx, dy),
                            textcoords="offset points", ha=ha, va=va,
                            fontsize=10.5, color=INK, linespacing=1.3)
            e = t.get_window_extent(renderer)
            chosen = (e.x0, e.y0, e.x1, e.y1)
        blocked.append(chosen)


def draw_shift(ax: plt.Axes, x: float, y0: float, y1: float, color: str,
               lw: float = 1.4, shrink: float = 5, min_arrow: float = 0.0) -> bool:
    """Draw an arrow from y0 to y1 at x.

    Return False when nothing moved. Shifts under `min_arrow` return True
    without an arrow, because a short arrowhead hides under the marker.
    """
    if abs(y1 - y0) < 0.002:
        return False
    if abs(y1 - y0) >= min_arrow:
        ax.annotate(
            "", xy=(x, y1), xytext=(x, y0), zorder=2.5,
            arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0,
                            shrinkB=shrink, mutation_scale=10),
        )
    return True


def summary_figure(
    agg: pd.DataFrame,
    harnesses: list[str],
    col: str = "strict_pass_rate",
    before_col: str | None = None,
    name: str = "summary_completion_vs_cost",
    subtitle_extra: str = "",
    footnote_extra: str = "",
) -> pd.DataFrame:
    """Mean completion vs mean cost, one point per (harness, model).

    With `before_col`, a faded marker shows the `before_col` score and an
    arrow points to the `col` score.
    """
    cols = ["cost", col] + ([before_col] if before_col else [])
    per_problem = agg.groupby(["harness", "model", "problem"], as_index=False)[cols].mean()
    summ = per_problem.groupby(["harness", "model"]).agg(
        cost=("cost", "mean"),
        cost_se=("cost", "sem"),
        completion=(col, "mean"),
        completion_se=(col, "sem"),
        **({"before": (before_col, "mean")} if before_col else {}),
        problems=("problem", "nunique"),
    )
    summ = summ.reset_index()
    model_cost = summ.groupby("model")["cost"].mean()
    ratio = model_cost[MODELS[1]] / model_cost[MODELS[0]]

    ylo = (summ["completion"] - summ["completion_se"]).min()
    yhi = (summ["completion"] + summ["completion_se"]).max()
    if before_col:
        ylo, yhi = min(ylo, summ["before"].min()), max(yhi, summ["before"].max())
    ylim = (np.floor(ylo * 20) / 20 - 0.05, min(1.0, np.ceil(yhi * 20) / 20 + 0.05))

    fig, axes = plt.subplots(1, 2, figsize=(13, 6.2), sharey=True)
    fig.subplots_adjust(left=0.08, right=0.97, top=0.80, bottom=0.25, wspace=0.12)
    for ax, model in zip(axes, MODELS):
        style_axes(ax)
        sub = summ[summ["model"] == model]
        xmax = (sub["cost"] + sub["cost_se"]).max()
        ax.set_xlim(0, xmax * 1.6)
        ax.set_ylim(*ylim)
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:.2f}"))
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v * 100:.0f}%"))

        items = []
        for h in harnesses:
            r = sub[sub["harness"] == h]
            if r.empty:
                continue
            r = r.iloc[0]
            label, color = HARNESSES[h]
            x, y, xe, ye = r["cost"], r["completion"], r["cost_se"], r["completion_se"]
            ax.errorbar(x, y, xerr=xe, yerr=ye, fmt="none", ecolor=color,
                        elinewidth=1.5, alpha=0.45, capsize=0, zorder=2)
            ax.plot(x, y, "o", ms=12, color=color, mec=SURFACE, mew=2, zorder=3)
            text = f"{label}\n{y * 100:.0f}% at ${x:.2f}"
            obstacles = [(x - xe, y, x + xe, y), (x, y - ye, x, y + ye)]
            if before_col:
                y0 = r["before"]
                ax.plot(x, y0, "o", ms=10, color=color, alpha=0.3, mec=SURFACE,
                        mew=1.5, zorder=2)
                draw_shift(ax, x, y0, y, color, lw=2, shrink=8)
                text = f"{label}\n{y0 * 100:.0f}% → {y * 100:.0f}% at ${x:.2f}"
                obstacles.append((x, min(y0, y), x, max(y0, y)))
            items.append(dict(x=x, y=y, text=text, obstacles=obstacles))
        place_labels(fig, ax, items)
        ax.set_title(model, loc="left", fontsize=13, color=INK, fontweight="bold")
        ax.set_xlabel("Mean cost per problem run (USD)", color=INK_2, fontsize=11)
    axes[0].set_ylabel(
        "Completion (share of all tests passed)", color=INK_2, fontsize=11
    )

    fig.text(
        0.08, 0.95, "Completion vs cost by harness",
        fontsize=16, color=INK, fontweight="bold",
    )
    fig.text(
        0.08, 0.895,
        f"Each model has its own cost axis; gpt-6.1-sol costs about {ratio:.0f}x more "
        "per problem run than gpt-6-luna.",
        fontsize=11, color=INK_2,
    )
    if subtitle_extra:
        fig.text(0.08, 0.86, subtitle_extra, fontsize=11, color=INK_2)
    n = int(summ["problems"].max())
    fig.text(
        0.08, 0.03,
        f"Each point averages {n} problems, with low and medium thinking pooled per problem. "
        "Bars show ±1 standard error across problems.\n"
        "Completion = strict pass rate (core + functionality + error + regression tests), "
        "averaged over a problem's checkpoints.\n"
        "Cost = total inference cost of one problem run, summed over its checkpoints."
        + footnote_extra,
        fontsize=9.5, color=INK_2, va="bottom", linespacing=1.5,
    )
    save(fig, name)
    return summ


def metric_figure(
    agg: pd.DataFrame,
    metric: str,
    harnesses: list[str],
    facet_by_harness: bool,
    col: str | None = None,
    before_col: str | None = None,
    name: str | None = None,
    subtitle: str | None = None,
    footnote_extra: str = "",
) -> None:
    """Metric vs cost per problem.

    With `before_col`, a faded marker shows each `before_col` value and an
    arrow points to the `col` value. Harness means get the same arrow.
    """
    spec = METRICS[metric]
    col = col or spec["col"]
    shape_of = dict(zip(PROBLEMS, SHAPES))
    cols = ["cost", col] + ([before_col] if before_col else [])

    if facet_by_harness:
        data = agg.groupby(["harness", "model", "problem"], as_index=False)[
            cols
        ].mean()
        facets = harnesses
        facet_key = "harness"
        facet_title = lambda h: HARNESSES[h][0]  # noqa: E731
        agg_note = "low and medium thinking pooled per problem"
    else:
        data = agg
        facets = THINKING
        facet_key = "thinking"
        facet_title = lambda t: f"{t} thinking"  # noqa: E731
        agg_note = "one point per harness, thinking level, and problem"

    ncol = len(facets)
    fig, axes = plt.subplots(
        len(MODELS), ncol, figsize=(5.6 * ncol + 1.2, 10.4), sharey=True, squeeze=False
    )
    fig.subplots_adjust(
        left=0.12, right=0.97, top=0.88, bottom=0.25, wspace=0.10, hspace=0.38
    )
    ylo, yhi = data[col].min(), data[col].max()
    if before_col:
        ylo, yhi = min(ylo, data[before_col].min()), max(yhi, data[before_col].max())

    for i, model in enumerate(MODELS):
        mdat = data[data["model"] == model]
        lo, hi = mdat["cost"].min(), mdat["cost"].max()
        for j, facet in enumerate(facets):
            ax = axes[i, j]
            style_axes(ax)
            sub = mdat[mdat[facet_key] == facet]
            for h in harnesses:
                hs = sub[sub["harness"] == h]
                if hs.empty:
                    continue
                color = HARNESSES[h][1]
                for _, r in hs.iterrows():
                    if before_col and draw_shift(
                        ax, r["cost"], r[before_col], r[col], color, shrink=6,
                        min_arrow=0.03,
                    ):
                        ax.scatter(
                            r["cost"], r[before_col],
                            marker=shape_of[r["problem"]],
                            s=70 if shape_of[r["problem"]] != "*" else 110,
                            color=color, alpha=0.25, edgecolors="none",
                            zorder=2, clip_on=False,
                        )
                    ax.scatter(
                        r["cost"], r[col],
                        marker=shape_of[r["problem"]],
                        s=95 if shape_of[r["problem"]] != "*" else 150,
                        color=color,
                        edgecolors=SURFACE,
                        linewidths=1.2,
                        alpha=0.9,
                        zorder=3,
                        clip_on=False,
                    )

                # Harness mean: geometric mean cost (log axis), arithmetic mean metric.
                cx, cy = geo_mean(hs["cost"]), hs[col].mean()
                ax.scatter(cx, cy, s=420, facecolors="none", edgecolors=color,
                           linewidths=2.5, zorder=2)
                if before_col:
                    by = hs[before_col].mean()
                    if draw_shift(ax, cx, by, cy, color, lw=2.2, shrink=11):
                        ax.scatter(cx, by, s=420, facecolors="none", edgecolors=color,
                                   linewidths=2, alpha=0.3, zorder=2)

            set_cost_axis(ax, lo, hi)
            set_pct_axis(ax, ylo, yhi)
            title = facet_title(facet)
            ax.set_title(
                f"{model}  ·  {title}",
                loc="left", fontsize=12, color=INK, fontweight="bold",
            )
            ax.set_xlabel("Cost per problem run (USD, log scale)",
                          color=INK_2, fontsize=10)
        axes[i, 0].set_ylabel(spec["label"], color=INK_2, fontsize=10.5)

    fig.text(0.12, 0.955, f"{spec['title']}  ({spec['better']})",
             fontsize=16, color=INK, fontweight="bold")
    if subtitle:
        fig.text(0.12, 0.94, subtitle, fontsize=11, color=INK_2, va="top",
                 linespacing=1.4)
    else:
        fig.text(
            0.12, 0.925,
            "Rows are models; each row has its own cost range, so compare harnesses "
            "within a row. Rings mark each harness's mean.",
            fontsize=11, color=INK_2,
        )

    harness_handles = [
        Line2D([], [], marker="o", ls="", ms=10, color=HARNESSES[h][1],
               mec=SURFACE, label=HARNESSES[h][0])
        for h in harnesses
    ]
    harness_handles.append(
        Line2D([], [], marker="o", ls="", ms=16, mew=3, color=INK_2,
               mfc="none", label="Harness mean")
    )
    task_handles = [
        Line2D([], [], marker=shape_of[p], ls="", ms=10 if shape_of[p] != "*" else 13,
               color=INK_2, mec=SURFACE, label=p)
        for p in PROBLEMS
    ]
    leg1 = fig.legend(
        handles=harness_handles, loc="lower left", bbox_to_anchor=(0.12, 0.15),
        ncol=len(harness_handles), frameon=False, fontsize=10.5,
        title="Harness (color)", title_fontsize=10.5, alignment="left",
        handletextpad=0.3, columnspacing=1.6,
    )
    fig.legend(
        handles=task_handles, loc="lower left", bbox_to_anchor=(0.12, 0.06),
        ncol=6, frameon=False, fontsize=10.5,
        title="Problem (shape)", title_fontsize=10.5, alignment="left",
        handletextpad=0.3, columnspacing=1.6,
    )
    for leg in fig.legends:
        leg.get_title().set_color(INK)
        for t in leg.get_texts():
            t.set_color(INK)
    fig.add_artist(leg1)

    fig.text(
        0.12, 0.008, va="bottom", linespacing=1.5, s=
        spec["define"] + "\n"
        f"Aggregation: {agg_note}. Metric = mean over the problem's checkpoints.\n"
        "Cost = total inference cost of one problem run, summed over its checkpoints "
        "(mean over runs where a cell has repeats)." + footnote_extra,
        fontsize=9, color=INK_2,
    )
    save(fig, name or f"{metric}_vs_cost")


def main() -> None:
    ck, notes = load_checkpoints()
    gaps = report_gaps(ck, notes)
    agg = aggregate(ck)

    harnesses = [h for h in HARNESSES if h in set(agg["harness"])]
    facet_by_harness = len(harnesses) > 3

    agg.to_csv(OUT_DIR / "per_problem_points.csv", index=False)
    summ = summary_figure(agg, harnesses)
    summ.to_csv(OUT_DIR / "summary_points.csv", index=False)
    for metric in METRICS:
        metric_figure(agg, metric, harnesses, facet_by_harness)

    coverage = agg.pivot_table(
        index="problem", columns=["model", "harness", "thinking"],
        values="runs", aggfunc="sum",
    )
    print(f"checkpoints loaded: {len(ck)}  points: {len(agg)}  harnesses: {harnesses}")
    missing = coverage.isna().sum().sum()
    print(f"empty (problem, model, harness, thinking) cells: {missing}")
    print("data gaps:")
    for g in gaps:
        print("  " + g)
    print(summ.to_string(index=False))


if __name__ == "__main__":
    main()
