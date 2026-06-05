# MLPerf Storage v3.0 — ANL Submission

Argonne National Laboratory submission for the [MLPerf Storage v3.0](https://github.com/mlcommons/storage) benchmark round.

## Key Dates

| Milestone | Date |
| --------- | ---- |
| Code feature freeze | May 29, 2026 |
| QA results due | Jun 5, 2026 |
| Benchmark freeze | Jun 12, 2026 |
| Submission deadline | **Jul 10, 2026 1PM PT** |
| Results publish | Aug 18, 2026 |

## Systems

- **Polaris** (ALCF) — Eagle/Lustre filesystem, NVIDIA A100
- **Aurora** (ALCF) — Flare/Lustre filesystem, Intel PVC (if time permits)

## Planned Workloads

| Workload | Division | Interface | Status |
| -------- | -------- | --------- | ------ |
| LLaMA3-8B checkpointing | closed | POSIX | 🔄 in progress |
| LLaMA3-70B checkpointing | closed | POSIX | 🔄 in progress |
| LLaMA3-405B checkpointing | closed | POSIX | 📋 planned |
| 3D-UNet training | closed | POSIX | 📋 planned |

## Repo Layout

```
case_studies/          # one subdir per workload run
  llama3-8b-eagle/
    problem/README.md  # task definition
    solution/          # agent result reports
results/               # raw benchmark output files
knowledge/             # validated facts, lessons, K-atoms
docs/
  timeline.md          # full submission timeline
  system_description.md
scripts/
  create_issue.py      # open a GH issue for a case study
  post_result.py       # post agent result to GH issue
agent/
  schema.yaml          # mlperf-storage-agent config
  CLAUDE.md            # agent instructions
```

## Agent

This project uses the `mlperf-storage-agent` (from the [AMSC agentic workflows](https://github.com/zhenghh04/agentic_workflows) repo) to automate benchmark runs and results collection.

Agent skills: `mlperf-setup`, `mlperf-generate`, `mlperf-run`, `mlperf-validate`, `mlperf-package`, `mlperf-submit`.

## Contact

- Huihuo Zheng (huihuo.zheng@anl.gov) — PI, storage benchmark lead
