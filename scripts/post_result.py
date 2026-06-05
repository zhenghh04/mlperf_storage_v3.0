#!/usr/bin/env python3
"""Post an agent benchmark result as a comment on the case study GitHub issue.

Usage:
    python scripts/post_result.py <workload> --iteration N
        [--task-id <clearml_id>] [--throughput-save X] [--throughput-load Y]
        [--status success|partial|blocked] [--repo org/name] [--dry-run]
"""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "zhenghh04/mlperf_storage_v3.0"

STATUS_ICON = {
    "success": "✅ Accepted",
    "partial": "⚠️ Needs revision",
    "blocked": "❌ Blocked",
}

def find_issue_number(workload: str, repo: str) -> str:
    result = subprocess.run(
        ["gh", "issue", "list", "--label", "case-study", "--state", "open",
         "--json", "number,title", "--jq",
         f'.[] | select(.title | contains("{workload}")) | .number',
         "--repo", repo],
        capture_output=True, text=True,
    )
    num = result.stdout.strip().splitlines()
    if not num:
        sys.exit(f"No open issue found for workload: {workload}")
    return num[0]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workload")
    ap.add_argument("--iteration", type=int, required=True)
    ap.add_argument("--task-id", default="")
    ap.add_argument("--status", default="success", choices=["success", "partial", "blocked"])
    ap.add_argument("--throughput-save", default="", help="Save throughput in GB/s")
    ap.add_argument("--throughput-load", default="", help="Load throughput in GB/s")
    ap.add_argument("--samples-per-sec", default="")
    ap.add_argument("--run-duration-min", default="")
    ap.add_argument("--notes", default="")
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    # Try to load from results file if it exists
    results_dir = ROOT / "results" / args.workload
    result_file = results_dir / f"iteration_{args.iteration:02d}.md" if results_dir.exists() else None
    result_text = result_file.read_text() if result_file and result_file.exists() else ""

    throughput_block = ""
    if args.throughput_save or args.throughput_load:
        throughput_block = f"""
### Throughput
| Metric | Value |
|--------|-------|
| Save | {args.throughput_save or 'N/A'} GB/s |
| Load | {args.throughput_load or 'N/A'} GB/s |
| Samples/s | {args.samples_per_sec or 'N/A'} |
| Run duration | {args.run_duration_min or 'N/A'} min |
"""

    artifacts_block = f"\n### Artifacts\n- ClearML task: `{args.task_id}`\n" if args.task_id else ""

    body = f"""## Agent Result — Iteration {args.iteration}

**Status:** {STATUS_ICON[args.status]}
{throughput_block}
{result_text}
{artifacts_block}
{f'**Notes:** {args.notes}' if args.notes else ''}"""

    issue_num = find_issue_number(args.workload, args.repo)
    cmd = ["gh", "issue", "comment", issue_num, "--body", body, "--repo", args.repo]

    print(f"Posting to issue #{issue_num}")
    if args.dry_run:
        print("DRY RUN — body preview:")
        print(body[:800])
        return
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"gh error: {result.stderr}")
    print(f"Comment posted: {result.stdout.strip()}")

if __name__ == "__main__":
    main()
