# MilestoneReforecast · local project reforecast desk

**Development preview 0.1.0. Real browser gate pending.** [日本語](README.ja.md) · [MIT](LICENSE)

A single-operator local workspace for fictional creative/software projects: task dependencies, anonymous equipment/build-slot capacity, baseline planning, recorded actuals and remaining effort, non-mutating capacity/duration comparison, explicit adoption, audit and recovery. No employee evaluation, financial advice or real schedules.

## Download and launch

Download [MilestoneReforecast-v0.1.0.zip](MilestoneReforecast-v0.1.0.zip), extract the whole archive, and run Python 3.11+ from the extracted **MilestoneReforecast** directory (not this repository root):

```sh
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

Open http://127.0.0.1:8786. All sample data are fictional, with no runtime network, login or purchase.

Alternatively verify the distribution from a checkout:

```sh
python verify_bundle.py MilestoneReforecast-v0.1.0.zip SHA256SUMS --extract milestone-extracted
cd milestone-extracted/MilestoneReforecast
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

Use a new extraction destination. The [external SHA-256 sidecar](SHA256SUMS) and verifier check the complete ZIP and safe member paths/full manifest; these checks detect inconsistency, not authenticity.

## Demonstration

Baseline predicts completion at slot 13. After actual task A starts and the explicit project clock advances to slot 2, a recorded remaining estimate of 3 pushes the forecast to 16. Try a scenario changing pending C to 7 slots and limiting BUILD capacity to 1 on [6,8). The complete forecast is slot 22. Review the baseline/forecast Gantt rows and resource capacity grids; compare the dependency-only lower bound and wait witnesses. Preview is pure; explicit adoption updates assumptions and the forecast record. Advancing the clock makes active remaining estimates stale, so no forecast is guessed. Restore, branch and export history non-destructively.

EXACT means finite exact enumeration completed. FEASIBLE means validated complete placement but optimality unproven; HOLD means review/no verified complete candidate. INFEASIBLE requires the model's lower-bound or exhaustive proof. OpenProject already provides baseline, dependency scheduling and resource management: this project chooses a bounded local anonymous-capacity reforecast and explicit actuals/recovery slice. No exclusive-feature, physical safety, real delivery guarantee or commercial validation claims.

## Verification

29 tests passed on local Python 3.12.16 (actual HTTP and SQLite included). Independent Cartesian start-vector oracle on 600 fixtures x two representations: 378 EXACT, 207 INFEASIBLE, 15 HOLD, all placements/objective/status equal. Real Chromium binary unavailable locally; the [workflow](.github/workflows/verify.yml) checks external ZIP SHA, every member manifest, tampering rejection, the extracted application tests, then official Playwright Chromium on a standard Ubuntu runner. Exact CI is pending, so this is not a formal release. No artifacts or paid runners.

Detailed bilingual guides, synthetic JSON backup, architecture and tests are inside the archive. Generic MIT infrastructure portions from GearTurnaround and QualityTraceDesk; model and workflow are new.
