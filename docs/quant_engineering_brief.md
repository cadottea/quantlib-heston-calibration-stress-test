# Quant Engineering Brief

## Summary

This project is a source-level QuantLib Heston calibration stress test.

It modifies QuantLib's Heston DAX calibration test to support held-out volatility-surface validation, hostile initialization regimes, environment-controlled optimizer selection, hybrid PSO-to-Levenberg-Marquardt calibration, and structured calibration telemetry.

The goal is practical quant-engineering validation: test whether a selected calibration control can recover low held-out pricing error more efficiently than local LM and weak or brute-force hybrid controls.

## What was modified

The public patch modifies:

`test-suite/hestonmodel.cpp`

The patch adds:

- held-out train/test splits over the DAX volatility calibration surface
- hostile Heston initialization regimes
- environment-controlled calibration mode selection
- bounded Heston parameter constraints
- hybrid PSO warm-start followed by LM refinement
- fallback telemetry for failed hybrid attempts
- held-out, train, and all-surface SSE reporting
- runtime and optimizer-stage diagnostics

The ordinary local LM-style path remains available unless the relevant environment variables are set.

## Why this matters

Heston calibration is sensitive to starting parameters and optimizer behavior.

A calibration can look acceptable in-sample while failing under hostile initialization or held-out surface validation. This project tests calibration robustness under those conditions.

For quant work, the important engineering question is not whether a single optimizer can fit one surface once. The important question is whether a calibration control can reliably recover the low-error region under stress and whether it can do so efficiently.

## Main result

Across the strongest logged 90-run held-out stress sweep:

| configuration | runs | mean held-out SSE | mean all-surface SSE | mean runtime |
|---|---:|---:|---:|---:|
| LM | 18 | 893690.033 | 1749134.628 | 0.32 s |
| Weak hybrid | 18 | 893690.033 | 1749134.628 | 0.35 s |
| Low-phi hybrid | 18 | 893690.033 | 1749134.628 | 0.35 s |
| Selected | 18 | 244.743 | 298.005 | 54.48 s |
| Brute-force hybrid | 18 | 244.742 | 298.004 | 127.41 s |

The selected control recovered essentially the same low-error held-out pricing solution as the brute-force hybrid control while running approximately 2.34x faster.

LM and weak hybrid controls remained at the catastrophic hostile-initialization error scale.

## Avoided pricing-error proxy

A separate avoided-error proxy converted held-out RMSE volatility error into an illustrative dollar-scaled pricing-error proxy using a fixed vega scale.

| metric | value |
|---|---:|
| rows evaluated | 9 |
| positive avoided-error rows | 9 / 9 |
| mean synthetic avoided-error proxy | 292731.76588723756 dollars |
| total synthetic avoided-error proxy | 2634585.892985138 dollars |
| mean runtime advantage versus brute-force hybrid | 2.4053176444978464x |

This is not realized trading alpha. It is an avoided-pricing-error proxy.

## Skills demonstrated

This project demonstrates:

- modifying a mature C++ quantitative finance library
- working inside QuantLib's model calibration and test-suite structure
- designing held-out validation for option-surface calibration
- constructing hostile initialization stress tests
- comparing local, weak hybrid, selected hybrid, and brute-force hybrid optimizer controls
- adding telemetry for calibration stages, failures, runtime, and held-out error
- building Python harnesses for experiment execution and CSV analysis
- creating public plots and reports that distinguish calibration robustness from trading alpha

## Claim boundary

This project supports a calibration robustness claim:

A source-level calibration modification can materially improve Heston calibration robustness under bad initial conditions and held-out surface stress tests.

It does not claim:

- live trading alpha
- historical trading profitability
- transaction-cost-adjusted PnL
- production-ready deployment
- superiority across all option models or market regimes

A stronger future version should use dated option-surface snapshots, information-available-at-time calibration, transaction costs, and out-of-sample PnL or hedge-error scoring.

## Reproducibility

The repository includes:

- a public QuantLib patch
- public Python analysis scripts
- CSV result artifacts
- public plots
- a main README
- a results summary

The main reproduction path is:

1. Apply the patch to a compatible QuantLib checkout.
2. Build the QuantLib test suite.
3. Run the held-out pricing sweep script.
4. Run the avoided-error proxy script.
5. Inspect the CSVs and plots.

See `README.md` and `RESULTS.md` for the full file list and headline numerical results.
