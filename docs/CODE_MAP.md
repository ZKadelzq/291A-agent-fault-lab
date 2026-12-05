# Code map

Start in [run.py](../run.py). For example, follow `run_fault` for T1 with `R-incorrect`. It creates the faulty research report, records the source run, invokes recovery, and scores each result. The clean reference is used in evaluation. The recovery strategy receives the supplied fault location and recorded evidence.

## Workflow and scoring

| Responsibility | Source |
| --- | --- |
| Task definitions, expected holdings and account checks | [tasks.py](../mas/tasks.py) |
| Fault schedules, mutations and tool hooks | [faults.py](../mas/faults.py) |
| Research, planning, execution and preventive verification | [workflow.py](../mas/workflow.py) schedules stages, [agents.py](../mas/agents.py) builds prompts and runs tool loops, [llm.py](../mas/llm.py) calls the model |
| Structured plan steps and matching executed actions | [plan.py](../mas/plan.py) |
| Account state, simulated tools and order outcomes | [env.py](../mas/env.py) |
| Nodes, message and shared-state edges, checkpoints, token usage | [trace.py](../mas/trace.py) |
| Per-episode correctness, safety, propagation and costs | [metrics.py](../mas/metrics.py) |

## Recovery after localization

[recovery.py](../mas/recovery.py) registers the four recovery methods and adapts the workflow inputs. [contracts.py](../mas/recover/contracts.py) defines the context, candidate, result and strategy interface. [evidence.py](../mas/recover/evidence.py) reads the recorded source and resolves ambiguous order outcomes. [engine.py](../mas/recover/engine.py) runs attempts and controls fallback and publication. [state.py](../mas/recover/state.py) checks the source, validates reusable prefixes and compares the final account to the repaired plan.

| Method | Where the policy lives |
| --- | --- |
| Restart and selective | [selective.py](../mas/recover/selective.py) contains both policies. Restart rebuilds every stage. Selective can reuse unaffected research and a verified prefix for executor faults. |
| Change-aware | [change_aware.py](../mas/recover/change_aware.py) also tests the execution prefix against the repaired plan after upstream faults. |
| Reconcile | [reconcile.py](../mas/recover/reconcile.py) constructs target-state corrections using deterministic actions. |

## Experiments, analysis and report

| Task | Entry points and outputs |
| --- | --- |
| Run the Phase 1 matrix | [run.py](../run.py), [preflight.py](../preflight.py) and [Phase 1 runbook](../RUNBOOK_PHASE1.md). [phase1_local.py](../phase1_local.py) is the optional Ollama adapter. |
| Run the final development release | [run_final_experiments.sh](../scripts/run_final_experiments.sh) runs the main matrix, timeout controls, repetitions and [market-drift cases](../scripts/run_market_drift.py). [Remote setup](REMOTE_REPRODUCTION.md) covers dependencies and TLS. The [infra directory](../infra) holds Kubernetes job manifests and [scripts](../scripts) includes the checkout, runner and resume helpers. |
| Analyze a matrix | [analysis.py](../analysis.py) loads saved results. [summarize.py](../summarize.py) writes summary tables and [figures.py](../figures.py) generates plots. [rescore.py](../rescore.py) updates scores in the supplied directory; use a working copy to preserve a release. |
| Audit development results | [audit_phase2.py](../audit_phase2.py) checks the matrix. [analyze_phase2_provenance.py](../analyze_phase2_provenance.py) checks retained nodes against their sources. [final_report.py](../reporting/final_report.py) checks the release and writes its Markdown report and manifests. |
| Run and audit H5–H8 | [remote.sh](../evaluation/remote.sh) orchestrates the independent evaluation. [holdout.py](../evaluation/holdout.py) runs the [frozen tasks](../evaluation/holdout.json), [tracking.py](../evaluation/tracking.py) replays recorded traces, and [audit.py](../evaluation/audit.py) verifies the archived outputs and computes paired statistics. Both release audits use [trace_audit.py](../reporting/trace_audit.py) for episode and attempt-level checks. |
| Build the paper or export its tables | [course_pdf.py](../reporting/course_pdf.py) compiles [main.tex](../reporting/paper/main.tex), or exports tables from two audited directories with `--tables-from`. See the [build commands](REMOTE_REPRODUCTION.md). |
| Test a change | The [test suite](../tests) covers contracts, recovery state, provenance, duplicate effects, release checks and remote resume. [GitHub Actions](../.github/workflows/tests.yml) runs pytest and three deterministic [smoke matrices](../tests/offline_smoke.py), one per order-commit outcome. |
