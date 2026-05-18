# Results Summary

## Visual summary

![QuantLib Heston calibration stress test](plots/00_all_public_quantlib_heston_plots.png)

## Aggregate held-out sweep

The strongest logged stress test used:

- 3 held-out volatility-surface split types
- 2 hostile Heston initialization regimes
- 3 seeds
- 5 configurations
- 90 total QuantLib test executions

Configurations:

- `LM`
- `Weak hybrid`
- `Low-phi hybrid`
- `Selected`
- `Brute-force hybrid`


## Label mapping

The public names below correspond to raw configuration labels retained in the CSV files:

| public label | raw CSV label |
|---|---|
| Selected | HCTRL_SELECTED |
| Brute-force hybrid | DUMB_STRONG |
| Weak hybrid | DUMB_WEAK |
| Low-phi hybrid | DUMB_LOWPHI |
| LM | LM |

## 90-run hostile held-out result

| configuration | runs | mean held-out SSE | mean all-surface SSE | mean runtime |
|---|---:|---:|---:|---:|
| LM | 18 | 893690.033 | 1749134.628 | 0.32 s |
| Weak hybrid | 18 | 893690.033 | 1749134.628 | 0.35 s |
| Low-phi hybrid | 18 | 893690.033 | 1749134.628 | 0.35 s |
| Selected | 18 | 244.743 | 298.005 | 54.48 s |
| Brute-force hybrid | 18 | 244.742 | 298.004 | 127.41 s |

## Main result

`Selected` recovered essentially the same low-error held-out pricing solution as `Brute-force hybrid`, while running approximately `2.34x` faster.

`LM`, `Weak hybrid`, and `Low-phi hybrid` remained at the catastrophic hostile-initialization error scale.

## Earlier CSV-backed held-out sweep

The included CSV-backed sweep gives this aggregate summary:

| configuration | mean held-out SSE | mean all-surface SSE | mean runtime |
|---|---:|---:|---:|
| Brute-force hybrid | 244.742000 | 298.003333 | 97.445703 |
| LM | 52124.511111 | 96004.811111 | 0.124448 |
| Selected | 244.743333 | 298.004667 | 40.835898 |

This smaller CSV-backed result is included because it provides durable row-level output.

## Synthetic avoided-error proxy

The synthetic avoided-error calculation evaluates 9 split-engine rows.

Result:

| metric | value |
|---|---:|
| rows evaluated | 9 |
| positive avoided-error rows | 9 / 9 |
| mean synthetic avoided-error proxy | 292731.76588723756 dollars |
| total synthetic avoided-error proxy | 2634585.892985138 dollars |
| mean runtime advantage versus Brute-force hybrid | 2.4053176444978464x |

## Status

This is alpha-proxy evidence, not realized trading alpha.

The result shows calibration robustness, held-out pricing-error reduction, and improved runtime relative to a brute-force strong hybrid control.

It does not show realized historical or live-market PnL.
