"""Review a development candidate from its IS grid and robustness checks."""

import math


class ResearchReviewer:
    def review(self, hypothesis, spec, grid_result, _history, _panel, *, max_rounds, stability, extra):
        metrics = grid_result.best.metrics
        score = metrics["sharpe"]
        flags = (stability or {}).get("flags", [])
        days = metrics["active_days"]
        changes = []
        result = {"source": "local_rules", "suggested_changes": changes}
        coverage = extra.get("coverage")
        if coverage and not coverage["valid"]:
            return {**result, "decision": "invalid_backtest",
                    "reasoning": "样本内全部参数组合未通过交易覆盖检查，仅展示覆盖率最高的组合。"}
        if days < 60 or not math.isfinite(score):
            return {**result, "decision": "abandon", "reasoning": f"仅有 {days} 个样本内活跃日，或 Sharpe 无法估计。"}
        description = f"样本内净 Sharpe {score:.2f}，活跃 {days} 日。"
        debate = extra.get("debate") or {}
        if debate.get("verdict") in ("concerns", "reject"):
            changes.append(debate["reason"])
            description += "逻辑质疑：" + debate["reason"]
        if score >= 0.5 and stability and not flags and not changes:
            return {**result, "decision": "accept", "reasoning": description + "通过当前样本内稳定性检查。"}
        if score > 0 or extra.get("round") == 1:
            if score <= 0:
                changes.append("打回 Agent 2/3，复核假设方向和交易成本，构造低换手变体并比较样本内净 Sharpe。")
            changes.append("比较同一机制的替代窗口或更稳健的归一化方式，并重新检查净收益与稳定性。")
            if flags:
                description += f"稳定性标记 {'、'.join(flags)}。"
            revised = spec.with_windows(tuple(grid_result.best_row.get("windows") or ()))
            if spec.compile(revised).metadata["canonical"] != spec.compile().metadata["canonical"]:
                result["revised"] = {"expression": revised, "explanation": "沿用样本内网格选定的窗口，待复核。"}
            return {**result, "decision": "optimize", "reasoning": description + "当前证据支持修改后复核。"}
        return {**result, "decision": "abandon", "reasoning": description + "收益证据不足。"}
