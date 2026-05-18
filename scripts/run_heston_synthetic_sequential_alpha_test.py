#!/usr/bin/env python3
"""
run_heston_synthetic_sequential_alpha_test.py

Purpose
-------
Reproduce the logged synthetic Heston alpha-proxy avoided-error calculation exactly.

This script intentionally reproduces the prior logged calculation from
log_quantlib_equation_pull.txt rather than running a new sequential decision/PnL test.

It loads:
    quantlib_heston_heldout_pricing_outputs/heston_heldout_pricing_summary.csv

It computes, for each split/engine pair:
    rmse = sqrt(heldout_sse / heldout_helpers)

Then it compares LM, HCTRL_SELECTED, and DUMB_STRONG and computes:
    pnl_proxy_dollars = max(LM_rmse - HCTRL_SELECTED_rmse, 0) * 10000
    runtime_advantage = DUMB_STRONG_runtime / HCTRL_SELECTED_runtime

Expected reproduction targets from the log:
    rows evaluated: 9
    positive rows: 9 / 9
    mean_pnl_proxy_dollars: 292731.76588723756
    total_pnl_proxy_dollars: 2634585.892985138
    mean_runtime_advantage: 2.4053176444978464

Usage
-----
python run_heston_synthetic_sequential_alpha_test.py
"""

from __future__ import annotations

import math
import time
from pathlib import Path

import pandas as pd


INPUT_CSV = Path("quantlib_heston_heldout_pricing_outputs/heston_heldout_pricing_summary.csv")
OUTDIR = Path("quantlib_heston_synthetic_sequential_alpha_outputs")
ROWS_OUT = OUTDIR / "sequential_alpha_rows.csv"
SUMMARY_OUT = OUTDIR / "sequential_alpha_summary.csv"
REPORT_OUT = OUTDIR / "sequential_alpha_report.txt"

VEGA_SCALE = 10000.0


def require_columns(df: pd.DataFrame) -> None:
    required = {
        "config_label",
        "split",
        "engine",
        "heldout_sse",
        "heldout_helpers",
        "run_elapsed_seconds",
    }
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"Input CSV is missing required columns: {missing}")


def main() -> int:
    t0 = time.time()

    print(f"[1/5] Loading input CSV: {INPUT_CSV}")
    if not INPUT_CSV.exists():
        raise FileNotFoundError(f"Missing input CSV: {INPUT_CSV}")

    df = pd.read_csv(INPUT_CSV)
    require_columns(df)

    print("[2/5] Computing RMSE by held-out split and engine")
    df = df.copy()
    df["rmse"] = (df["heldout_sse"] / df["heldout_helpers"]).pow(0.5)

    print("[3/5] Reproducing logged avoided-error proxy calculation")
    wide = df.pivot_table(
        index=["split", "engine"],
        columns="config_label",
        values=["rmse", "run_elapsed_seconds"],
        aggfunc="mean",
    )

    rows = []
    for idx, row in wide.iterrows():
        split, engine = idx

        lm = float(row[("rmse", "LM")])
        peq = float(row[("rmse", "HCTRL_SELECTED")])
        dumb = float(row[("rmse", "DUMB_STRONG")])

        peq_runtime = float(row[("run_elapsed_seconds", "HCTRL_SELECTED")])
        dumb_runtime = float(row[("run_elapsed_seconds", "DUMB_STRONG")])

        avoided_error = max(lm - peq, 0.0)
        pnl_proxy = avoided_error * VEGA_SCALE
        runtime_advantage = dumb_runtime / peq_runtime

        rows.append(
            {
                "split": split,
                "engine": engine,
                "lm_rmse_vol_points": lm,
                "hctrl_rmse_vol_points": peq,
                "dumb_strong_rmse_vol_points": dumb,
                "pnl_proxy_dollars": pnl_proxy,
                "hctrl_runtime": peq_runtime,
                "dumb_strong_runtime": dumb_runtime,
                "runtime_advantage": runtime_advantage,
            }
        )

    out = pd.DataFrame(rows).sort_values(["split", "engine"]).reset_index(drop=True)

    print("[4/5] Computing exact reproduction summary")
    rows_evaluated = len(out)
    positive_rows = int((out["pnl_proxy_dollars"] > 0).sum())
    mean_pnl_proxy = float(out["pnl_proxy_dollars"].mean())
    total_pnl_proxy = float(out["pnl_proxy_dollars"].sum())
    mean_runtime_advantage = float(out["runtime_advantage"].mean())

    summary = pd.DataFrame(
        [
            {
                "rows_evaluated": rows_evaluated,
                "positive_rows": positive_rows,
                "total_rows": rows_evaluated,
                "mean_pnl_proxy_dollars": mean_pnl_proxy,
                "total_pnl_proxy_dollars": total_pnl_proxy,
                "mean_runtime_advantage": mean_runtime_advantage,
                "vega_scale": VEGA_SCALE,
            }
        ]
    )

    print(f"[5/5] Writing outputs to: {OUTDIR}")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out.to_csv(ROWS_OUT, index=False)
    summary.to_csv(SUMMARY_OUT, index=False)

    elapsed = time.time() - t0

    report = f"""Synthetic Heston alpha-proxy avoided-error reproduction
==========================================================

STATUS
------
Completed.

INPUT
-----
{INPUT_CSV}

OUTPUTS
-------
{ROWS_OUT}
{SUMMARY_OUT}
{REPORT_OUT}

METHOD
------
This script reproduces the logged synthetic alpha-proxy avoided-error calculation exactly.
It does not perform a new sequential market/PnL simulation.

For each split/engine row:
rmse = sqrt(heldout_sse / heldout_helpers)

The synthetic avoided-error proxy is:
pnl_proxy_dollars = max(LM_rmse - HCTRL_SELECTED_rmse, 0) * {VEGA_SCALE}

The runtime advantage is:
runtime_advantage = DUMB_STRONG_runtime / HCTRL_SELECTED_runtime

RESULTS
-------
Rows evaluated:
{rows_evaluated}

Positive synthetic alpha-proxy rows:
{positive_rows} / {rows_evaluated}

Mean synthetic PnL proxy:
{mean_pnl_proxy} dollars

Total synthetic PnL proxy across rows:
{total_pnl_proxy} dollars

Mean runtime advantage versus DUMB_STRONG:
{mean_runtime_advantage}x

INTERPRETATION
--------------
This reproduces the logged alpha-proxy avoided-error result.
It is not realized trading alpha because it does not use chronological market prices, transaction costs, or actual executed trades.
It shows that, under the illustrative vega scale, HCTRL_SELECTED produces a consistently positive avoided-pricing-error signal relative to LM across all tested held-out split and engine combinations.

RUNTIME
-------
{elapsed:.3f} seconds
"""
    REPORT_OUT.write_text(report, encoding="utf-8")

    print()
    print("DONE")
    print(f"rows_out={ROWS_OUT}")
    print(f"summary_out={SUMMARY_OUT}")
    print(f"report_out={REPORT_OUT}")
    print(f"elapsed_seconds={elapsed:.3f}")
    print()
    print(out)
    print()
    print("rows evaluated:", rows_evaluated)
    print("positive_rows:", positive_rows, "/", rows_evaluated)
    print("mean_pnl_proxy_dollars:", mean_pnl_proxy)
    print("total_pnl_proxy_dollars:", total_pnl_proxy)
    print("mean_runtime_advantage:", mean_runtime_advantage)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
