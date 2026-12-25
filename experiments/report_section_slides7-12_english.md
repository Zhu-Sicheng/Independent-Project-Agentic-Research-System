# Report section: Comparative Experiments (Slides 7–12)

## Comparative Experiments

Experiments are conducted on the same idea units and the same upstream Agent-1/Agent-2 artifacts, so that the two configurations in each experiment start from identical hypotheses and differ only in the presence and information level of the debater. Specifically, the four A/B experiments reuse the same 51 idea units; within each unit, both configurations use the same set of hypotheses. A fifth, controlled experiment on a fixed pool of expressions is added to isolate the effect of the debater from expression-sampling noise.

### Experiment design

Table 1 summarises the five experiments. Experiments 1–4 are same-idea A/B comparisons: Experiment 1 compares a debater with basic information against no debater; Experiment 2 compares a debater with data information against a debater with basic information; Experiment 3 compares a debater with full information against a debater with data information; Experiment 4 compares a debater with full information against no debater. Experiment 5 is a controlled reviewer experiment: the same 3,703 expressions and the same IS evidence are reviewed twice, once without and once with the debater's objections.

**Table 1. Design of the comparative experiments.**

| Experiment | Two configurations (full names) | Idea count | Unique factors (two configurations) | Parallelism |
|---|---|---|---|---|
| Experiment 1 | Debater with basic information vs no debater | 500 | 353 / 358 | 7 workers × 2 configurations |
| Experiment 2 | Debater with data information vs debater with basic information | 500 | 511 / 504 | 7 workers × 2 configurations |
| Experiment 3 | Debater with full information vs debater with data information | 500 | 509 / 512 | 7 workers × 2 configurations |
| Experiment 4 | Debater with full information vs no debater | 500 | 442 / 473 | 24 workers (at most 9 pipelines concurrently) |
| Experiment 5 | Same expressions, same IS evidence: reviewer without debate vs reviewer with debate | — | 3,703 expressions | Two reviewer conditions |

The shared settings are as follows:

- Experiments 1–4 reuse the same Agent-1/2 outputs (51 idea units); the same unit uses the same hypotheses in both configurations.
- All experiments use the same parameters: `rounds=2`, `max_idea_rounds=2`, `max_evals=8`, and `max_expressions_per_idea=2`.
- Evaluation uses a unified reduced protocol: the IS stability battery is disabled and per-figure rendering is skipped, while OS and Holdout metrics are still computed at the display layer. This setting is identical for both configurations.
- The metrics are the number of unique factors, the counts of accept/optimize/abandon decisions, IS statistics, OS and Holdout statistics, factor-set overlap (Jaccard), and unit-level paired comparison. Experiment 5 additionally reports bootstrap confidence intervals, the Fisher exact test, and the McNemar test.

### Debater A/B comparisons

The four same-idea comparisons toggle only the presence or information level of the debater. Two results stand out.

First, the factor sets produced by the two configurations overlap very little. The Jaccard similarity between the two configurations is 0.047 in Experiment 1, 0.070 in Experiment 2, 0.077 in Experiment 3, and 0.074 in Experiment 4. These values indicate that the debater changes the generated factor sets substantially: under the same hypotheses, LLM sampling and debater feedback jointly determine the generation trajectory.

![Figure 1](report_assets/fig1_jaccard_en.png)

**Figure 1. Factor-set Jaccard similarity between the two configurations in Experiments 1–4 (source: Slide 9, left).**

Second, the debater changes the decision structure. Configurations with a debater assign more candidates to optimize, meaning that the candidates are asked to be revised in response to the objections raised by the debater. In Experiment 1, the share of optimize decisions is 32.9% with debater (basic information) and 12.6% without debater; in Experiment 4, it is 32.1% with debater (full information) and 12.3% without debater. When both configurations contain a debater, the difference in optimize share is much smaller: 31.7% vs 31.5% in Experiment 2 and 33.6% vs 30.3% in Experiment 3. In contrast, the number of accept decisions is close between the two configurations in every experiment: 22 vs 20, 34 vs 30, 26 vs 31, and 24 vs 27.

![Figure 2](report_assets/fig2_optimize_share_en.png)

**Figure 2. Share of optimize decisions by configuration in Experiments 1–4 (%; source: Slide 9, right).**

**Table 2. IS, OS, and Holdout statistics for the two configurations in Experiments 1–4.**

| Experiment | Configuration | Unique factors | accept | Median IS | IS > 1 | OS > 0 | Holdout > 0 | Both > 0 |
|---|---|---|---|---|---|---|---|---|
| Experiment 1 | Debater with basic information | 353 | 22 | 0.182 | 37 | 52.0% | 44.3% | 28.0% |
| Experiment 1 | No debater | 358 | 20 | 0.178 | 42 | 55.3% | 46.3% | 30.6% |
| Experiment 2 | Debater with data information | 511 | 34 | 0.209 | 62 | 56.2% | 49.3% | 35.0% |
| Experiment 2 | Debater with basic information | 504 | 30 | 0.189 | 55 | 52.1% | 45.7% | 30.5% |
| Experiment 3 | Debater with full information | 509 | 26 | 0.193 | 47 | 53.8% | 46.0% | 31.6% |
| Experiment 3 | Debater with data information | 512 | 31 | 0.158 | 56 | 49.2% | 45.7% | 28.7% |
| Experiment 4 | Debater with full information | 442 | 24 | 0.187 | 52 | 56.9% | 46.6% | 34.0% |
| Experiment 4 | No debater | 473 | 27 | 0.191 | 57 | 57.5% | 49.0% | 34.0% |

Table 2 shows that the OS and Holdout statistics do not point in a consistent direction across experiments: the share of OS-positive expressions is higher in the with-debater configuration in Experiments 2 and 3 but lower in Experiments 1 and 4, and the share with both OS and Holdout Sharpe positive shows no consistent ranking. The differences are small, and their signs vary across experiments.

A paired comparison at the idea-unit level leads to a similar conclusion. For each unit, the best IS Sharpe achieved by the two configurations is compared. The mean best IS Sharpe per unit is slightly lower in the with-debater configuration in all four experiments (1.126 vs 1.212, 1.184 vs 1.186, 1.096 vs 1.114, and 1.119 vs 1.197 for Experiments 1–4), but the gaps are small, and each experiment contains only 32–50 paired units with limited factor-set overlap. The single-run differences therefore remain within sampling noise.

### Controlled reviewer experiment

Experiment 5 isolates the effect of the debater from expression sampling. A frozen pool of 3,703 unique canonical expressions, together with their IS evidence, was reviewed once under each of two conditions: one in which only the IS evidence was provided to the reviewer, and one in which the debater's objections were provided in addition. Because the expressions and the IS evidence were identical across the two conditions, the sampling difference that confounds the A/B comparisons above was removed; this is the only same-expression controlled comparison in this project. The OS and Holdout periods were used only after the decisions, to evaluate the accepted pool.

**Table 3. Results of Experiment 5.**

| Reviewer condition | Accepts | Accepted-pool precision (95% CI) | High-quality accepts per 1,000 candidates |
|---|---|---|---|
| Without debate | 56 | 75.0% (62.5%–85.7%) | 11.3 |
| With debate | 20 | 80.0% (60.0%–95.0%) | 4.3 |

![Figure 3](report_assets/fig3_experiment5_en.png)

**Figure 3. Results of Experiment 5: number of accepts (left), accepted-pool precision with 95% CI (middle), and high-quality accepts per 1,000 candidates (right) (source: Slide 11).**

Figure 3 summarises the results. The accepted-pool precision is +5.0 percentage points higher in the with-debate condition (95% bootstrap CI [−17.1, +25.0] percentage points; one-sided Fisher p = 0.453), but this difference is not statistically distinguishable from zero. The McNemar test shows that the reduction in accepts comes from 55 accepts unique to the without-debate condition versus 19 unique to the with-debate condition. Decision flips are concentrated in the abandon-to-optimize transition (633 expressions), with smaller numbers of accept-to-optimize (22), accept-to-abandon (33), and abandon-to-accept (11) flips. The debater therefore reduces accept output without a statistically detectable improvement in the quality of the accepted pool.

### Conclusions

At the framework level, the pipeline runs stably end-to-end. Data isolation is enforced: the simulation, review, and debate processes see only IS data, while OS and Holdout appear only at the display layer. The engineering stack is complete, including the parallel run driver, the experiment store, the evolving field cards, and the continuous-integration test suite.

For Experiments 1–4, the factor sets produced by the two configurations barely overlap under the same ideas (Jaccard 0.047–0.077), so the debater changes the generation trajectory. Configurations with a debater have a higher optimize share, while accept counts are close between the two configurations. The directions of the IS, OS, and Holdout differences vary across experiments, and the single-run differences remain within sampling noise.

In Experiment 5, with debate lowers the accept count from 56 to 20; precision rises from 75% to 80%, with the 95% confidence interval crossing zero (p = 0.45); and high-quality accepts per 1,000 candidates fall from 11.3 to 4.3. The debater is therefore better described as a process and review modifier than as a performance enhancer; there is no evidence yet that it improves factor performance.

**Overall judgment.** The evidence does not yet support a performance gain from the debater. Its value confirmed so far lies in the review and revision process.

---

*Table and figure notes: Table 1 = Slide 7; Table 2 and Figures 1–2 = Slides 9–10; Table 3 and Figure 3 = Slide 11; conclusions = Slide 12.*
