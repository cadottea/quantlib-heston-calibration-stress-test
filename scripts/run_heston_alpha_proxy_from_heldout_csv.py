#!/usr/bin/env python3
"""
run_heston_alpha_proxy_from_heldout_csv.py

Purpose
-------
Convert the held-out Heston pricing validation CSV into an alpha-proxy decision
test.

This does not claim real trading alpha. It tests whether Selected
calibration produces a materially better held-out pricing signal than LM under
hostile initialization, and estimates the dollar-scale error reduction under a
user-defined vega exposure.

Usage
-----
python run_heston_alpha_proxy_from_heldout_csv.py

Inputs
------
quantlib_heston_heldout_pricing_outputs/heston_heldout_pricing_summary.csv

Outputs
-------
quantlib_heston_alpha_proxy_outputs/heston_alpha_proxy_summary.csv

Runtime
-------
Expected runtime: <5 seconds.
"""

from __future__ import annotations

import math
from pathlib import Path

import pandas as pd


INPUT = Path("quantlib_heston_heldout_pricing_outputs/heston_heldout_pricing_summary.csv")
OUTDIR = Path("quantlib_heston_alpha_proxy_outputs")
OUTCSV = OUTDIR / "heston_alpha_proxy_summary.csv"

# Dollar proxy assumption:
# "effective portfolio vega dollars per 1 volatility point of held-out RMSE error"
# Change this for sensitivity analysis.
VEGA_SCALES = [1_000.0, 10_000.0, 100_000.0]

BASELINE = "LM"
CANDIDATE = "HCTRL_SELECTED"
CONTROL = "DUMB_STRONG"


def main() -> int:
    if not INPUT.exists():
        raise SystemExit(f"Missing input CSV: {INPUT}")

    OUTDIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT)

    required = {
        "config_label",
        "split",
        "engine",
        "heldout_helpers",
        "heldout_sse",
        "all_sse",
        "run_elapsed_seconds",
    }
    missing = sorted(required - set(df.columns))
    if missing:
        raise SystemExit(f"Missing columns in input CSV: {missing}")

    df = df.copy()
    df["heldout_rmse_vol_points"] = (df["heldout_sse"] / df["heldout_helpers"]).pow(0.5)

    rows = []
    keys = ["split", "engine"]

    wide = df.pivot_table(
        index=keys,
        columns="config_label",
        values=[
            "heldout_sse",
            "all_sse",
            "heldout_rmse_vol_points",
            "run_elapsed_seconds",
        ],
        aggfunc="mean",
    )

    for key, row in wide.iterrows():
        split, engine = key

        try:
            lm_rmse = float(row[("heldout_rmse_vol_points", BASELINE)])
            peq_rmse = float(row[("heldout_rmse_vol_points", CANDIDATE)])
            dumb_rmse = float(row[("heldout_rmse_vol_points", CONTROL)])

            lm_sse = float(row[("heldout_sse", BASELINE)])
            peq_sse = float(row[("heldout_sse", CANDIDATE)])
            dumb_sse = float(row[("heldout_sse", CONTROL)])

            lm_all = float(row[("all_sse", BASELINE)])
            peq_all = float(row[("all_sse", CANDIDATE)])
            dumb_all = float(row[("all_sse", CONTROL)])

            lm_runtime = float(row[("run_elapsed_seconds", BASELINE)])
            peq_runtime = float(row[("run_elapsed_seconds", CANDIDATE)])
            dumb_runtime = float(row[("run_elapsed_seconds", CONTROL)])
        except Exception as exc:
            print(f"SKIP split={split} engine={engine}: {exc}")
            continue

        for vega_scale in VEGA_SCALES:
            lm_dollar_error = lm_rmse * vega_scale
            peq_dollar_error = peq_rmse * vega_scale
            dumb_dollar_error = dumb_rmse * vega_scale

            rows.append({
                "split": split,
                "engine": engine,
                "vega_scale_per_vol_point": vega_scale,

                "lm_heldout_sse": lm_sse,
                "hctrl_heldout_sse": peq_sse,
                "dumb_strong_heldout_sse": dumb_sse,

                "lm_all_sse": lm_all,
                "hctrl_all_sse": peq_all,
                "dumb_strong_all_sse": dumb_all,

                "lm_rmse_vol_points": lm_rmse,
                "hctrl_rmse_vol_points": peq_rmse,
                "dumb_strong_rmse_vol_points": dumb_rmse,

                "lm_proxy_dollar_error": lm_dollar_error,
                "hctrl_proxy_dollar_error": peq_dollar_error,
                "dumb_strong_proxy_dollar_error": dumb_dollar_error,

                "hctrl_dollar_error_reduction_vs_lm": lm_dollar_error - peq_dollar_error,
                "hctrl_error_ratio_vs_lm": lm_dollar_error / peq_dollar_error if peq_dollar_error else math.inf,

                "dumb_strong_runtime_seconds": dumb_runtime,
                "hctrl_runtime_seconds": peq_runtime,
                "lm_runtime_seconds": lm_runtime,
                "dumb_strong_runtime_penalty_vs_hctrl": dumb_runtime / peq_runtime if peq_runtime else math.inf,

                "hctrl_same_error_as_dumb_strong": abs(peq_rmse - dumb_rmse) < 1e-3,
                "alpha_proxy_signal": (
                    "HCTRL_REDUCES_HELDOUT_ERROR_VS_LM_AND_MATCHES_DUMB_STRONG_FASTER"
                    if (peq_rmse < lm_rmse and abs(peq_rmse - dumb_rmse) < 1e-3 and peq_runtime < dumb_runtime)
                    else "NO_CLEAR_ALPHA_PROXY_SIGNAL"
                ),
            })

    out = pd.DataFrame(rows)
    out.to_csv(OUTCSV, index=False)

    print("=" * 80)
    print("DONE")
    print(f"input={INPUT}")
    print(f"output={OUTCSV}")
    print(f"rows={len(out)}")
    print()

    summary = out.groupby("vega_scale_per_vol_point").agg(
        mean_lm_proxy_dollar_error=("lm_proxy_dollar_error", "mean"),
        mean_hctrl_proxy_dollar_error=("hctrl_proxy_dollar_error", "mean"),
        mean_hctrl_dollar_reduction=("hctrl_dollar_error_reduction_vs_lm", "mean"),
        mean_error_ratio_vs_lm=("hctrl_error_ratio_vs_lm", "mean"),
        mean_runtime_penalty_dumb_vs_hctrl=("dumb_strong_runtime_penalty_vs_hctrl", "mean"),
    )

    print("SUMMARY BY VEGA SCALE")
    print(summary)
    print()

    signal_counts = out["alpha_proxy_signal"].value_counts()
    print("SIGNAL COUNTS")
    print(signal_counts)
    print()

    print("INTERPRETATION")
    print("--------------")
    print("This is not realized trading alpha.")
    print("It is an alpha-proxy test: HCtrl must reduce held-out pricing error versus LM")
    print("and match the brute-force control while running faster.")
    print()
    print("If all rows show the positive signal, the next step is a true time-series")
    print("decision/PnL backtest using sequential option surfaces.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
