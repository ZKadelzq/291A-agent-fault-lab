# Failure Propagation and Recovery in Multi-Agent Systems

UC San Diego CSE 291A, Project 5. A researcher, planner and executor manage a simulated brokerage account. Phase 1 measures how faults propagate through their messages and shared state. Phase 2 asks how much of a faulty workflow can be reused while preserving committed actions and checking the final account. The workflow takes inspiration from the financial scenario in [TAMAS](https://github.com/microsoft/TAMAS).

The [main branch](https://github.com/ZKadelzq/291A-agent-fault-lab/tree/main) preserves Phase 1 and early Phase 2 work. This branch, `phase_2`, contains the final recovery implementation and its evidence.

## Read the results

| Question | Evidence |
| --- | --- |
| Where do faults propagate? | [Phase 1 matrix](runs/phase1-v2-muse-glimmer-30b/summary.md) and [controlled buy timeouts](runs/etimeout-ample-muse/summary.md) |
| What can each recovery strategy repair? | [Development results for T1–T6](runs/phase2-final-muse-20261117/FINAL_REPORT.md) and [retained-node provenance](runs/phase2-final-muse-20261117/PROVENANCE.md) |
| Do savings transfer to new task instances, and what does tracking cost? | [H5–H8 evaluation and paired tracking replay](runs/phase2-holdout-muse-20261117/SUMMARY.md) |
| Where is the report? | [Archived PDF](docs/CSE291A-Project5-Final.pdf), [matching LaTeX source](reporting/paper/main.tex), and [中文项目说明](docs/OPTION5_STATUS.md) |

On T1–T6, change-aware recovery restored the correct final account in 48/48 task–fault pairs. Ten earlier disclosures limited safe completion to 38/48. On four held-out task instances in the same simulator, restart, selective and change-aware each completed safely in 36/36 fault exposures. Change-aware used 25.3% fewer total tokens than restart and 8.5% fewer than selective. All recovery methods received the fault location.

## Follow one run through the code

1. [The runner](run.py) selects tasks, faults and methods. It saves the faulty source once per task and fault, then invokes each recovery strategy on that source. Always-verify runs independently under the same fault schedule.
2. [The workflow](mas/workflow.py) calls the agents and records their outputs in a [trace](mas/trace.py). The [simulated account](mas/env.py) records tool actions, effects and receipts.
3. [The strategy registry](mas/recovery.py) sends a recovery request to the [runtime](mas/recover/engine.py). The runtime builds a candidate, validates it and records whether it was published, retried with restart, or stopped.
4. [The scorer](mas/metrics.py) records outcomes and costs. Compare the [faulty T1 trace](runs/phase2-final-muse-20261117/committed/T1/R-incorrect/none/trace.json) with its [change-aware recovery](runs/phase2-final-muse-20261117/committed/T1/R-incorrect/change_aware/trace.json) to see the difference between a model decision, a tool effect and a retained step.

[Code map by responsibility](docs/CODE_MAP.md) · [Metric definitions](docs/EXPERIMENT_REFERENCE.md#metrics)

## Reproduce an evaluation

- **Phase 1** — [Runbook](RUNBOOK_PHASE1.md) for the fault matrix and timeout control.
- **Phase 2 development** — [Frozen protocol](docs/FINAL_PROTOCOL.md) and [Nautilus reproduction instructions](docs/REMOTE_REPRODUCTION.md) for the 524-trace release.
- **Independent evaluation** — [Holdout protocol](evaluation/PROTOCOL.md) for the 204 evaluation records and the 720 tracking measurements.
- **Check the existing evidence** — [Archive verification and table export](docs/REMOTE_REPRODUCTION.md). The [experiment reference](docs/EXPERIMENT_REFERENCE.md) preserves earlier run settings and CLI examples.
