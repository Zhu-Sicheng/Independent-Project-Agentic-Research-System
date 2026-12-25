# 图片放置说明（中文）

当前 report 的 “Comparative Experiments” 部分（第 7–12 页）共使用 **3 张图**（英文版），文件都在 `experiments/report_assets/`，并已按位置嵌入 [report_section_slides7-12_english.md](report_section_slides7-12_english.md)。中文旧版图片也保留在同一目录。

## 一、图放在哪

| 顺序 | 放在哪个位置 | 图片文件 | 对应 PPT 页 | 图的内容 |
|---|---|---|---|---|
| Figure 1 | `Debater A/B comparisons` 第一段（Jaccard 结果）之后 | `report_assets/fig1_jaccard_en.png` | 第 9 页左图 | 因子集合 Jaccard：Experiment 1–4 两组配置之间的重叠程度（0.047 / 0.070 / 0.077 / 0.074） |
| Figure 2 | `Debater A/B comparisons` 第二段（optimize 占比）之后、Table 2 之前 | `report_assets/fig2_optimize_share_en.png` | 第 9 页右图 | optimize 决策占比（%，Experiment 1–4 共 8 条配置） |
| Figure 3 | `Controlled reviewer experiment` 的结果段之后（Table 3 之后） | `report_assets/fig3_experiment5_en.png` | 第 11 页 | Experiment 5 三联图：accept 数量、accepted-pool precision（含 95% CI）、每 1000 个候选的优质 accept |

**说明**

- 三张英文图是按 PPT 中相同数据重新绘制的（200 dpi，全英文坐标/标题/图例）；中文原图保留为不带 `_en` 的文件。
- 第 8 页的 campaign 走势图（原 `campaign.png`）在本版本中**没有使用**：按你的要求，背景 campaign 表已经全部删除，报告只保留 Experiment 1–5。
- 第 3 页的 Pipeline 架构图英文版已生成：`report_assets/architecture_en.png`（本节目录未使用，可用于 framework 部分）。
- 第 8 页 campaign 走势图英文版已生成：`report_assets/campaign_en.png`（当前报告未使用，仅备用）。

## 二、LaTeX 插入代码

Preamble 需要 `\usepackage{graphicx}`。

```latex
% Figure 1：放在 Debater A/B comparisons 第一段之后
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.62\textwidth]{figures/fig1_jaccard_en.png}
  \caption{Factor-set Jaccard similarity between the two configurations in Experiments 1--4.}
  \label{fig:jaccard}
\end{figure}

% Figure 2：放在 Debater A/B comparisons 第二段之后、Table 2 之前
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.85\textwidth]{figures/fig2_optimize_share_en.png}
  \caption{Share of optimize decisions by configuration in Experiments 1--4 (\%).}
  \label{fig:optimize}
\end{figure}

% Figure 3：放在 Controlled reviewer experiment 的结果段之后
\begin{figure}[htbp]
  \centering
  \includegraphics[width=\textwidth]{figures/fig3_experiment5_en.png}
  \caption{Results of Experiment 5: number of accepts (left), accepted-pool precision with 95\% CI (middle), and high-quality accepts per 1,000 candidates (right).}
  \label{fig:exp5}
\end{figure}
```

正文里的引用可以写成：

- "... and 0.074 in Experiment 4 (Figure~\ref{fig:jaccard})."
- "... 22 vs 20, 34 vs 30, 26 vs 31, and 24 vs 27 (Figure~\ref{fig:optimize})."
- "The results are summarised in Table~\ref{tab:exp5} and Figure~\ref{fig:exp5}."

（相应表格 label 建议：`tab:exp-design` / `tab:exp-ab` / `tab:exp5`，与之前给你的 Table 1 LaTeX 对应。）

## 三、文件位置

```
experiments/
├── report_section_slides7-12_english.md     # 英文正文（已内嵌 3 张图）
├── report_images_placement_zh.md            # 本说明
└── report_assets/
    ├── fig1_jaccard_en.png                  # Figure 1（英文版）
    ├── fig2_optimize_share_en.png           # Figure 2（英文版）
    ├── fig3_experiment5_en.png              # Figure 3（英文版）
    ├── architecture_en.png                  # 备用：Pipeline 架构图（英文版）
    ├── campaign_en.png                      # 备用：campaign 走势图（英文版）
    ├── fig1_jaccard.png                     # 中文旧版
    ├── fig2_optimize_share.png              # 中文旧版
    └── fig3_experiment5.png                 # 中文旧版
```
