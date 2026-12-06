"""Analyse the frozen-candidate reviewer A/B.

Primary endpoint (pre-registered): accepted-pool precision = share of reviewer
"accept" factors whose displayed OOS and holdout Sharpe are both positive.
Secondary: accepted OOS/holdout medians, quality-adjusted accept yield, decision
flips (McNemar) and verdict-group decisions. Reports bootstrap CIs and Fisher
exact tests.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
POOL = REPO / ".git" / "frozen_pool"
OUT = REPO / "experiments" / "20261206-frozen-review-ab"
ARMS = ("control", "treatment")


def load_rows() -> list[dict]:
    rows = {}
    for path in sorted((POOL / "results").glob("shard-*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if row.get("error"):
                continue
            if row.get("control_decision") and row.get("treatment_decision"):
                rows[row["expression"]] = row
    return list(rows.values())


def accepted(rows: list[dict], decision_key: str) -> list[dict]:
    return [row for row in rows if row.get(decision_key) == "accept"]


def good(row: dict) -> bool:
    try:
        return float(row["oos_sharpe"]) > 0 and float(row["holdout_sharpe"]) > 0
    except (TypeError, ValueError, KeyError):
        return False


def precision(rows: list[dict]) -> float | None:
    if not rows:
        return None
    return sum(good(row) for row in rows) / len(rows)


def median(rows: list[dict], key: str) -> float | None:
    values = []
    for row in rows:
        try:
            value = float(row[key])
        except (TypeError, ValueError, KeyError):
            continue
        if np.isfinite(value):
            values.append(value)
    return float(np.median(values)) if values else None


def bootstrap_precision(rows: list[dict], samples: int = 20000, seed: int = 7) -> tuple[float, float]:
    if not rows:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    outcomes = np.array([1.0 if good(row) else 0.0 for row in rows])
    n = len(outcomes)
    draws = rng.choice(outcomes, size=(samples, n), replace=True).mean(axis=1)
    return float(np.percentile(draws, 2.5)), float(np.percentile(draws, 97.5))


def bootstrap_diff(rows_a: list[dict], rows_b: list[dict], samples: int = 20000, seed: int = 11):
    if not rows_a or not rows_b:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    a = np.array([1.0 if good(row) else 0.0 for row in rows_a])
    b = np.array([1.0 if good(row) else 0.0 for row in rows_b])
    diffs = np.array(
        [
            rng.choice(a, size=len(a), replace=True).mean()
            - rng.choice(b, size=len(b), replace=True).mean()
            for _ in range(samples)
        ]
    )
    return float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))


def write_csv(path: Path, rows: list[dict], decision_key: str) -> None:
    columns = [
        "expression", "decision", "is_sharpe", "oos_sharpe", "holdout_sharpe",
        "debate_verdict", "debate_severity", "source", "good", "reason",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "expression": row.get("expression"),
                    "decision": row.get(decision_key),
                    "is_sharpe": row.get("is_sharpe"),
                    "oos_sharpe": row.get("oos_sharpe"),
                    "holdout_sharpe": row.get("holdout_sharpe"),
                    "debate_verdict": row.get("debate_verdict"),
                    "debate_severity": row.get("debate_severity"),
                    "source": row.get("source"),
                    "good": good(row),
                    "reason": row.get(f"{decision_key}_reason"),
                }
            )


def main() -> None:
    from scipy.stats import binomtest, fisher_exact

    rows = load_rows()
    OUT.mkdir(parents=True, exist_ok=True)
    n = len(rows)
    control_accepts = accepted(rows, "control_decision")
    treatment_accepts = accepted(rows, "treatment_decision")
    control_good = sum(good(row) for row in control_accepts)
    treatment_good = sum(good(row) for row in treatment_accepts)

    decisions = {
        arm: dict(Counter(row.get(f"{arm}_decision") for row in rows)) for arm in ARMS
    }
    p_control = precision(control_accepts)
    p_treatment = precision(treatment_accepts)
    ci_control = bootstrap_precision(control_accepts)
    ci_treatment = bootstrap_precision(treatment_accepts)
    diff = (p_treatment or 0) - (p_control or 0)
    ci_diff = bootstrap_diff(treatment_accepts, control_accepts)

    fisher = fisher_exact(
        [[treatment_good, len(treatment_accepts) - treatment_good],
         [control_good, len(control_accepts) - control_good]],
        alternative="greater",
    )
    # McNemar on accept vs not-accept
    b = sum(
        1 for row in rows
        if row.get("control_decision") == "accept" and row.get("treatment_decision") != "accept"
    )
    c = sum(
        1 for row in rows
        if row.get("treatment_decision") == "accept" and row.get("control_decision") != "accept"
    )
    mcnemar = binomtest(c, b + c, 0.5, alternative="greater") if (b + c) else None

    flips = defaultdict(int)
    for row in rows:
        flips[(row.get("control_decision"), row.get("treatment_decision"))] += 1

    verdict_accepts = {}
    for arm in ARMS:
        table = defaultdict(Counter)
        for row in rows:
            table[row.get("debate_verdict") or "none"][row.get(f"{arm}_decision")] += 1
        verdict_accepts[arm] = {verdict: dict(counts) for verdict, counts in table.items()}

    yield_control = control_good / n * 1000 if n else None
    yield_treatment = treatment_good / n * 1000 if n else None

    result = {
        "n_candidates": n,
        "decisions": decisions,
        "accepts": {
            "control": len(control_accepts),
            "treatment": len(treatment_accepts),
        },
        "good_accepts": {"control": control_good, "treatment": treatment_good},
        "accepted_precision": {
            "control": p_control,
            "treatment": p_treatment,
            "difference": diff,
            "control_ci95": ci_control,
            "treatment_ci95": ci_treatment,
            "difference_ci95": ci_diff,
        },
        "fisher_exact_one_sided": {
            "odds_ratio": float(fisher.statistic),
            "p_value": float(fisher.pvalue),
        },
        "accepted_oos_median": {
            "control": median(control_accepts, "oos_sharpe"),
            "treatment": median(treatment_accepts, "oos_sharpe"),
        },
        "accepted_holdout_median": {
            "control": median(control_accepts, "holdout_sharpe"),
            "treatment": median(treatment_accepts, "holdout_sharpe"),
        },
        "quality_adjusted_yield_per_1000": {
            "control": yield_control,
            "treatment": yield_treatment,
        },
        "decision_flips": {f"{a}->{b}": count for (a, b), count in sorted(flips.items())},
        "mcnemar_accept": {
            "control_accept_treatment_not": b,
            "treatment_accept_control_not": c,
            "p_value_one_sided": float(mcnemar.pvalue) if mcnemar else None,
        },
        "verdict_decisions": verdict_accepts,
    }
    (OUT / "comparison.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, default=float), encoding="utf-8"
    )
    write_csv(OUT / "accepted_control.csv", control_accepts, "control_decision")
    write_csv(OUT / "accepted_treatment.csv", treatment_accepts, "treatment_decision")

    # plot
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    labels = ["control", "treatment"]
    counts = [len(control_accepts), len(treatment_accepts)]
    ax.bar(labels, counts, color=["#c46a3a", "#2f5d8a"])
    ax.set_title("reviewer accepts")
    for index, value in enumerate(counts):
        ax.text(index, value, str(value), ha="center", va="bottom")
    ax = axes[1]
    precisions = [p_control or 0, p_treatment or 0]
    errors = [
        [precisions[0] - ci_control[0], ci_control[1] - precisions[0]],
        [precisions[1] - ci_treatment[0], ci_treatment[1] - precisions[1]],
    ]
    ax.bar(labels, precisions, color=["#c46a3a", "#2f5d8a"], yerr=np.array(errors).T, capsize=6)
    ax.set_ylim(0, 1)
    ax.set_title("accepted-pool precision (both OOS & holdout > 0), 95% bootstrap CI")
    for index, value in enumerate(precisions):
        ax.text(index, value + 0.02, f"{value:.3f}", ha="center", va="bottom")
    fig.tight_layout()
    fig.savefig(OUT / "comparison.png", dpi=140)
    plt.close(fig)

    # README
    def fmt(value, digits=3):
        return "-" if value is None else f"{value:.{digits}f}"

    lines = [
        "# 固定表达式 Reviewer A/B：Debater 是否能提升 accept 池精度",
        "",
        "## 实验设计",
        "",
        f"- 冻结候选池：从历史 experiment store 中取 **{n}** 条唯一 canonical 表达式，"
        "每条都已有 IS 证据与展示层 OOS/holdout 结果（历史所有 run 的 evaluations.json）。",
        "- 同一条表达式只重新做一次 **reviewer 决策**，两种条件：",
        "  - **control**：reviewer 只看到冻结的 IS 证据；",
        "  - **treatment**：reviewer 额外看到 debater 的质疑（field 级信息：字段卡片 + "
        "本 run 历史；debater 对每个候选重新生成一次，两臂使用同一条质疑）。",
        "- 除 debater 质疑外，表达式、假设、IS 指标、reviewer prompt 完全一致；"
        "OOS/holdout 只在决策完成后用于评估，不进入决策，符合数据隔离。",
        "- 预注册主指标：**accepted-pool precision = accept 因子中 OOS>0 且 holdout>0 的比例**；"
        "辅指标：accept 的 OOS/holdout 中位数、每 1000 个候选的优质 accept 产出、决策翻转率。",
        "",
        "## 主结果",
        "",
        "| 指标 | control（无 debate） | treatment（有 debate） |",
        "|---|---|---|",
        f"| accept 数量 | {len(control_accepts)} | {len(treatment_accepts)} |",
        f"| 优质 accept（OOS>0 且 holdout>0） | {control_good} | {treatment_good} |",
        f"| **accepted-pool precision** | **{fmt(p_control)}** [{fmt(ci_control[0])}, {fmt(ci_control[1])}] | "
        f"**{fmt(p_treatment)}** [{fmt(ci_treatment[0])}, {fmt(ci_treatment[1])}] |",
        f"| precision 差值（treatment−control） | \\u2014 | **{fmt(diff)}** "
        f"[{fmt(ci_diff[0])}, {fmt(ci_diff[1])}] |",
        f"| Fisher 单侧 p（treatment 更优） | \\u2014 | {fmt(fisher.pvalue)} |",
        f"| accept OOS 中位数 | {fmt(median(control_accepts, 'oos_sharpe'))} | "
        f"{fmt(median(treatment_accepts, 'oos_sharpe'))} |",
        f"| accept holdout 中位数 | {fmt(median(control_accepts, 'holdout_sharpe'))} | "
        f"{fmt(median(treatment_accepts, 'holdout_sharpe'))} |",
        f"| 每 1000 候选的优质 accept | {fmt(yield_control, 1)} | {fmt(yield_treatment, 1)} |",
        "",
        "## 决策结构",
        "",
        "| decision | control | treatment |",
        "|---|---|---|",
        f"| accept | {decisions['control'].get('accept', 0)} | {decisions['treatment'].get('accept', 0)} |",
        f"| optimize | {decisions['control'].get('optimize', 0)} | {decisions['treatment'].get('optimize', 0)} |",
        f"| abandon | {decisions['control'].get('abandon', 0)} | {decisions['treatment'].get('abandon', 0)} |",
        "",
        f"- 决策翻转（control→treatment）：{dict(flips)}",
        f"- McNemar（accept vs 非 accept）：b={b}, c={c}, 单侧 p="
        f"{fmt(float(mcnemar.pvalue) if mcnemar else None)}",
        "",
        "## 按 debater verdict 分组的决策",
        "",
    ]
    for verdict in ("sound", "concerns", "reject"):
        c_counts = (verdict_accepts["control"].get(verdict) or {})
        t_counts = (verdict_accepts["treatment"].get(verdict) or {})
        lines.append(
            f"- {verdict}: control {c_counts} → treatment {t_counts}"
        )
    lines += [
        "",
        "## 解读与限制",
        "",
        f"- 这是目前唯一把 **Agent 3 采样差异**排除掉的对照：同一批表达式、同一份 IS 证据，"
        f"只切换 debater 质疑。",
        f"- 冻结证据缺少 stability 与 yearly 明细（原始 run 未完整落盘），因此这里的 accept 率"
        f"低于完整流水线；但两臂看到的证据完全一致，差值仍可归因于 debater。",
        f"- 主指标在 {len(control_accepts)}/{len(treatment_accepts)} 个 accept 上估计，"
        f"bootstrap CI 已给出；若 CI 跨 0 则不构成显著证据。",
        f"- OOS/holdout 只用于评估，未进入 reviewer 决策；本实验是一次性元评估。",
        "",
        "![comparison](comparison.png)",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(
        json.dumps(
            {
                "n_candidates": n,
                "accepts": result["accepts"],
                "good_accepts": result["good_accepts"],
                "precision": result["accepted_precision"],
                "fisher_p": result["fisher_exact_one_sided"]["p_value"],
                "flips": result["decision_flips"],
                "mcnemar_p": result["mcnemar_accept"]["p_value_one_sided"],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
