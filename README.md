# QuantLib Heston Calibration Stress Test

This repository documents a source-level QuantLib calibration experiment on the Heston DAX volatility calibration test.

The project modifies QuantLib test-suite code to add:

- held-out volatility-surface validation splits
- hostile Heston initialization regimes
- an environment-controlled hybrid PSO-to-LM calibration path
- telemetry for calibration stages, held-out error, runtime, and optimizer behavior
- public analysis scripts and plots for reproducing the result

The purpose is to test whether a selected Heston calibration control can recover low held-out pricing error more efficiently than local Levenberg-Marquardt and weak or brute-force hybrid controls.


## Main visual summary

![QuantLib Heston calibration stress test](plots/00_all_public_quantlib_heston_plots.png)

Color key: red = failed/high-error controls; green = selected control; orange = brute-force successful control; blue = runtime-ratio support.

For a concise hiring-oriented quant-engineering summary, see [`docs/quant_engineering_brief.md`](docs/quant_engineering_brief.md).

For context on why this intervention was tested despite related methods existing in the literature, see [`docs/literature_alignment.md`](docs/literature_alignment.md).

## Why this matters

Heston calibration can be sensitive to initialization and optimizer behavior. A calibration method that looks acceptable in-sample can still fail under bad initial parameters or held-out surface tests.

This case study asks a practical quant-engineering question:

Can a source-level optimizer/control modification make Heston calibration more robust under hostile initialization and held-out volatility-surface stress?

The answer in this experiment is yes, with important limitations.

## Headline result

Across the strongest 90-run held-out stress sweep:

- `LM` failed under hostile initialization.
- `Weak hybrid` and `Low-phi hybrid` failed similarly to LM.
- `Brute-force hybrid` recovered the low-error solution but was slower.
- `Selected` recovered essentially the same low-error solution as `Brute-force hybrid` while running about `2.34x` faster.

This is not a claim of realized trading alpha. It is a calibration robustness and held-out pricing-error result.

## Main numerical results

From the 90-run hostile held-out sweep:

| configuration | mean held-out SSE | mean all-surface SSE | mean runtime |
|---|---:|---:|---:|
| LM | 893690.033 | 1749134.628 | 0.32 s |
| Weak hybrid | 893690.033 | 1749134.628 | 0.35 s |
| Low-phi hybrid | 893690.033 | 1749134.628 | 0.35 s |
| Selected | 244.743 | 298.005 | 54.48 s |
| Brute-force hybrid | 244.742 | 298.004 | 127.41 s |

The successful selected control matched the brute-force hybrid control’s pricing-error quality while running about `2.34x` faster.

## Alpha-proxy avoided-error result

A separate synthetic avoided-error calculation converted held-out RMSE volatility error into an illustrative dollar-scaled proxy using a fixed vega scale.

Result:

- rows evaluated: `9`
- positive synthetic alpha-proxy rows: `9 / 9`
- mean synthetic avoided-error proxy: `292731.76588723756` dollars
- total synthetic avoided-error proxy: `2634585.892985138` dollars
- mean runtime advantage versus `Brute-force hybrid`: `2.4053176444978464x`

This is still not realized trading alpha. It is an avoided-pricing-error proxy.

## Public files

- `patches/quantlib_heston_public_patch_hestonmodel.diff`
- `scripts/run_heston_heldout_pricing_sweep.py`
- `scripts/run_heston_alpha_proxy_from_heldout_csv.py`
- `scripts/run_heston_synthetic_sequential_alpha_test.py`
- `data/heston_heldout_pricing_summary.csv`
- `data/heston_alpha_proxy_summary.csv`
- `data/sequential_alpha_rows.csv`
- `data/sequential_alpha_summary.csv`
- `plots/00_all_public_quantlib_heston_plots.png`
- `plots/01_main_option_pricing_error_reduction.png`
- `plots/02_same_error_less_runtime.png`
- `plots/03_avoided_pricing_error_proxy.png`
- `plots/04_90run_hostile_option_pricing_error_reduction.png`
- `plots/05_runtime_error_stress_map.png`
- `plots/06_runtime_advantage_by_split_engine.png`


## Label mapping

The public names below correspond to raw configuration labels retained in the CSV files:

| public label | raw CSV label |
|---|---|
| Selected | HCTRL_SELECTED |
| Brute-force hybrid | DUMB_STRONG |
| Weak hybrid | DUMB_WEAK |
| Low-phi hybrid | DUMB_LOWPHI |
| LM | LM |

## Patch summary

The public patch modifies `test-suite/hestonmodel.cpp`.

The patch adds:

- `HCTRL_HESTON_HELDOUT_SPLIT`
  - `NONE`
  - `MATURITY_EVEN_HELDOUT`
  - `STRIKE_EVEN_HELDOUT`
  - `CHECKERBOARD_HELDOUT`

- `HCTRL_HESTON_INIT_REGIME`
  - `BASELINE_INIT`
  - `BAD_LOW_VOL`
  - `BAD_HIGH_VOL`
  - additional hostile-regime probes

- `HCTRL_QUANTLIB_CALIBRATION_OPTIMIZER`
  - `LM`
  - `HYBRID_PSO_LM`

- PSO control variables:
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_AGENTS`
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_K`
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_THRESHOLD`
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_LEVY_ALPHA`
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_C1`
  - `HCTRL_QUANTLIB_CALIBRATION_PSO_C2`
  - `HCTRL_QUANTLIB_SEED`

The default path preserves ordinary LM-style behavior unless the environment variables are set.

## Reproduction sketch

Apply the patch to a compatible QuantLib checkout, build the test suite, then run the held-out sweep script.

The QuantLib test used here is:

`QuantLibTests/HestonModelTests/testDAXCalibration`

The local executable path used in this experiment was:

`quantlib_eq_pull_sandbox_calibration_import_20260507_134224/build/test-suite/quantlib-test-suite`

The public sweep script expects that executable path unless edited.

Basic reproduction flow:

1. Apply `patches/quantlib_heston_public_patch_hestonmodel.diff`.
2. Build QuantLib test suite.
3. Run `scripts/run_heston_heldout_pricing_sweep.py`.
4. Run `scripts/run_heston_alpha_proxy_from_heldout_csv.py`.
5. Run `scripts/run_heston_synthetic_sequential_alpha_test.py`.
6. Inspect the CSVs and plots.

## Interpretation

The result supports a practical quant-engineering claim:

A source-level calibration modification can materially improve Heston calibration robustness under bad initial conditions and held-out surface stress tests.

The strongest supported claim is calibration robustness and held-out pricing-error recovery. The unsupported claim is live or historical trading profitability.

## Next stronger test

A stronger future version should use dated option-surface snapshots, information-available-at-time calibration, transaction costs, and out-of-sample PnL or hedge-error scoring.

---

## See also

- [`lean-cross-impact-no-price-manipulation`](https://github.com/cadottea/lean-cross-impact-no-price-manipulation) — Lean 4 machine-verified proof that passivity conditions exclude price manipulation in nonlinear multi-asset impact models (0 sorry, 0 custom axioms).
- [`qcl-native-pack-001`](https://github.com/cadottea/qcl-native-pack-001) — Audited, Lean-compatible engine package for QuantConnect/Lean research workflows (contact-gated).
- [`whisper-decoder-control-basin`](https://github.com/cadottea/whisper-decoder-control-basin) — Decoder-scoring intervention for whisper.cpp — 11-18% relative WER reduction on hard test subsets, small and medium models.
