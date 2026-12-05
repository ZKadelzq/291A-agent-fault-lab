# Failure Propagation and Recovery in Multi-Agent Systems

Course project (Option 5). A small **Researcher → Planner → Executor** workflow on a simulated,
stateful finance environment. We inject controlled faults, measure how far they propagate, and
compare full restart, always-verify, selective recovery, change-aware recovery and target-state reconciliation.

## Where to find each phase

| Phase | Branch and scope | Start here |
| --- | --- | --- |
| Phase 1 | `main` preserves the fault-propagation experiments and an early Phase 2 implementation. | [Phase 1 results](runs/phase1-v2-muse-glimmer-30b/summary.md) · [Run instructions](RUNBOOK_PHASE1.md) |
| Phase 2 | [`phase_2`](https://github.com/ZKadelzq/291A-agent-fault-lab/tree/phase_2) contains the final recovery code, evaluated on Nautilus. | [Development results](https://github.com/ZKadelzq/291A-agent-fault-lab/blob/phase_2/runs/phase2-final-muse-20261117/FINAL_REPORT.md) · [Independent evaluation and tracking overhead](https://github.com/ZKadelzq/291A-agent-fault-lab/blob/phase_2/runs/phase2-holdout-muse-20261117/SUMMARY.md) · [Reproduction guide](https://github.com/ZKadelzq/291A-agent-fault-lab/blob/phase_2/docs/REMOTE_REPRODUCTION.md) |

**Report in this repository.** The [PDF](https://github.com/ZKadelzq/291A-agent-fault-lab/blob/phase_2/docs/CSE291A-Project5-Final.pdf) and [LaTeX source](https://github.com/ZKadelzq/291A-agent-fault-lab/blob/phase_2/reporting/paper/main.tex) are archived on `phase_2`.

## Read the Phase 1 code

1. [run.py](run.py) selects the tasks, fault schedule and methods. [workflow.py](mas/workflow.py) runs the researcher, planner and executor. Their prompts and tool loops are in [agents.py](mas/agents.py).
2. [faults.py](mas/faults.py) defines the intervention. [env.py](mas/env.py) implements the simulated account and tools. [trace.py](mas/trace.py) records what each node consumed and produced.
3. [tasks.py](mas/tasks.py) checks the account and [metrics.py](mas/metrics.py) measures propagation and safety. [summarize.py](summarize.py) and [figures.py](figures.py) turn saved results into tables and plots.
4. To inspect one case, compare the [clean T1 trace](runs/phase1-v2-muse-glimmer-30b/T1/clean/none/trace.json) with [T1 after a wrong research rating](runs/phase1-v2-muse-glimmer-30b/T1/R-incorrect/none/trace.json). The [separate timeout control](runs/etimeout-ample-muse/summary.md) shows what happens when the account can afford a duplicate buy.

The Phase 1 report draws on the 156-episode matrix and 30-episode timeout control. The [experiment reference](docs/EXPERIMENT_REFERENCE.md) contains the full repository layout, metric definitions, CLI options and early recovery experiments. The [test suite](tests) and [CI workflow](.github/workflows/tests.yml) cover regression and deterministic execution.
