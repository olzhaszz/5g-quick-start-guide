#!/usr/bin/env python3
"""Compute onboarding time improvement from baseline vs new guide user test data."""
import argparse, csv, statistics

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    args = ap.parse_args()

    with open(args.data, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    baseline = [float(r["baseline_minutes"]) for r in rows]
    new = [float(r["new_minutes"]) for r in rows]

    b_avg = statistics.mean(baseline)
    n_avg = statistics.mean(new)
    improvement = (b_avg - n_avg) / b_avg * 100.0 if b_avg else 0.0

    print(f"Participants: {len(rows)}")
    print(f"Baseline avg (min): {b_avg:.1f}")
    print(f"New guide avg (min): {n_avg:.1f}")
    print(f"Improvement: {improvement:.0f}%")
    print(f"Example: {b_avg:.0f} min → {n_avg:.0f} min")

if __name__ == "__main__":
    main()
