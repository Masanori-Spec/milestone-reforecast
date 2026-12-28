# MilestoneReforecast · local project reforecast desk

**Formal distribution candidate v1.0.0 — exact development CI passed, exact formal CI pending.** [日本語](README.ja.md) · [MIT](LICENSE)

A single-operator local workspace for fictional creative/software projects: task dependencies, anonymous equipment/build-slot capacity, baseline planning, recorded actuals and remaining effort, non-mutating capacity/duration comparison, explicit adoption, audit and recovery. No employee evaluation, financial advice or real schedules.

## Download and launch

Download [MilestoneReforecast-v1.0.0.zip](MilestoneReforecast-v1.0.0.zip), extract the whole archive, and run Python 3.11+ from the extracted **MilestoneReforecast** directory (not this repository root):

```sh
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

Open http://127.0.0.1:8786. All sample data are fictional, with no runtime network, login or purchase.

Alternatively verify the distribution from a checkout:

```sh
python verify_bundle.py MilestoneReforecast-v1.0.0.zip SHA256SUMS --extract milestone-extracted
cd milestone-extracted/MilestoneReforecast
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

Use a new extraction destination. The [external SHA-256 sidecar](SHA256SUMS) and verifier check the complete ZIP and safe member paths/full manifest; these checks detect inconsistency, not authenticity.

## Demonstration

Baseline predicts completion at slot 13. After actual task A starts and the explicit project clock advances to slot 2, a recorded remaining estimate of 3 pushes the forecast to 16. Try a scenario changing pending C to 7 slots and limiting BUILD capacity to 1 on [6,8). The complete forecast is slot 22. Review the baseline/forecast Gantt rows and resource capacity grids; compare the dependency-only lower bound and wait witnesses. Preview is pure; explicit adoption updates assumptions and the forecast record. Advancing the clock makes active remaining estimates stale, so no forecast is guessed. Restore, branch and export history non-destructively.

EXACT means finite exact enumeration completed. FEASIBLE means validated complete placement but optimality unproven; HOLD means review/no verified complete candidate. INFEASIBLE requires the model's lower-bound or exhaustive proof. OpenProject already provides baseline, dependency scheduling and resource management: this project chooses a bounded local anonymous-capacity reforecast and explicit actuals/recovery slice. No exclusive-feature, physical safety, real delivery guarantee or commercial validation claims.

## Verification

29 tests passed on local Python 3.12.16 (actual HTTP and SQLite included). Independent Cartesian start-vector oracle on 600 fixtures x two representations: 378 EXACT, 207 INFEASIBLE, 15 HOLD, all placements/objective/status equal. The development preview's exact ZIP passed [GitHub Actions run 52292984592](https://github.com/Masanori-Spec/milestone-reforecast/actions/runs/52292984592), job 161720822554, commit `dc5ca7cdf724e97618f2058b88f2d41756ef2706`, on December 28 2026: outer SHA-256, 22 manifest members, three negative tampering checks, 29 backend/oracle/HTTP tests and 15 actual Chromium checks (Chrome Headless Shell 151.0.7922.34; 9 desktop workflows, 6 mobile viewport screens; zero page errors and external requests). The verified preview archive SHA-256 was `779ba91cf2481fc878cf2b06258d91e0d0a4534e5d934405cd54f53acd2c4cd4`. This v1.0.0 release candidate preserves the application's, examples' and tests' source bytes, including their original 0.1.0/development UI/server marker; only documentation and package metadata are revised. The separate formal archive has its own checksum and exact CI gate pending, and is not represented as already passing browser CI. No visual screenshot review, physical-device testing, formal accessibility audit or real delivery/schedule guarantees. The [workflow](.github/workflows/verify.yml) explicitly tests the formal ZIP, no paid runners or artifact uploads.

Detailed bilingual guides, synthetic JSON backup, architecture and tests are inside the archive. Generic MIT infrastructure portions from GearTurnaround and QualityTraceDesk; model and workflow are new.
