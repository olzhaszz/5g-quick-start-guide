# 5G Quick Start Guide (Docs-as-Code) + Diagrams

A portfolio project showing customer-style technical documentation using **Markdown + Git**, plus diagrams, glossary, and a user test dataset.

> The included user test dataset is **demo data** designed to show ~**30–40%** onboarding time reduction.
> Replace it with your real test results.

## Contents
- `guide/quick_start.md`
- `guide/troubleshooting.md` (10+ cases)
- `assets/diagrams/` (SVG diagrams)
- `glossary/glossary.csv` (telecom terms)
- `data/user_test_sample.csv` (baseline vs. new guide times)
- `scripts/calc_onboarding_improvement.py` (computes improvement %)

## Run
```bash
python scripts/calc_onboarding_improvement.py --data data/user_test_sample.csv
```
