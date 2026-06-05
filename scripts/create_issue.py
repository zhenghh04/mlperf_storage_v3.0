#!/usr/bin/env python3
"""Create a GitHub issue for a MLPerf Storage benchmark run.

Usage:
    python scripts/create_issue.py <workload> [--system <system>] [--repo org/name] [--dry-run]

Example:
    python scripts/create_issue.py llama3-8b-checkpoint --system "Polaris / Eagle (Lustre)"
"""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "zhenghh04/mlperf_storage_v3.0"

WORKLOAD_META = {
    "llama3-8b-checkpoint":  {"nodes": 1,   "procs": 8,    "ckpt_size": "105 GB",  "priority": "HIGH"},
    "llama3-70b-checkpoint": {"nodes": 8,   "procs": 64,   "ckpt_size": "912 GB",  "priority": "HIGH"},
    "llama3-405b-checkpoint":{"nodes": 64,  "procs": 512,  "ckpt_size": "5.29 TB", "priority": "MEDIUM"},
    "llama3-1t-checkpoint":  {"nodes": 128, "procs": 1024, "ckpt_size": "18 TB",   "priority": "LOW"},
    "3d-unet-training":      {"nodes": None, "procs": None, "ckpt_size": "N/A",     "priority": "MEDIUM"},
    "resnet50-training":     {"nodes": None, "procs": None, "ckpt_size": "N/A",     "priority": "MEDIUM"},
    "kvcache-inference":     {"nodes": None, "procs": None, "ckpt_size": "N/A",     "priority": "MEDIUM"},
    "vdb-inference":         {"nodes": None, "procs": None, "ckpt_size": "N/A",     "priority": "LOW"},
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workload", choices=list(WORKLOAD_META.keys()))
    ap.add_argument("--system", default="Polaris / Eagle (Lustre)")
    ap.add_argument("--interface", default="POSIX")
    ap.add_argument("--division", default="closed")
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    meta = WORKLOAD_META[args.workload]
    title = f"run: {args.workload} — {args.system}"

    node_info = f"{meta['nodes']} nodes / {meta['procs']} procs" if meta["nodes"] else "TBD"
    body = f"""## Workload
`{args.workload}` | division: `{args.division}` | interface: `{args.interface}`

## System
{args.system}

## Closed-Division Config
- Nodes: {node_info}
- Checkpoint size: {meta['ckpt_size']}
- Priority: {meta['priority']}

## Success Criteria
- [ ] Run duration ≥ 30 min
- [ ] ≥3 stable consecutive checkpoints (< 5% throughput variance)
- [ ] Save and load throughput reported separately (GB/s)
- [ ] Results validated against reference implementation
- [ ] Hardware disclosure complete

## Agent Instructions
1. Run `/mlperf-setup` to verify environment
2. Run `/mlperf-generate --workload {args.workload}` if data not present
3. Run `/mlperf-run --workload {args.workload} --division {args.division} --interface {args.interface.lower()}`
4. Run `/mlperf-validate` on results
5. Post results as comment on this issue
"""

    cmd = ["gh", "issue", "create",
           "--title", title,
           "--label", "case-study,in-progress",
           "--body", body,
           "--repo", args.repo]

    print(f"Title: {title}")
    if args.dry_run:
        print("DRY RUN — body preview:")
        print(body)
        return
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"gh error: {result.stderr}")
    print(f"Issue created: {result.stdout.strip()}")

if __name__ == "__main__":
    main()
