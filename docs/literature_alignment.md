# Literature Alignment and Motivation

## Why this intervention was tested

Hybrid global-local optimization is a known strategy for difficult calibration problems. The point of this repository is not to claim that PSO-to-LM calibration is a new optimizer category.

The point is narrower and more practical:

A selected hybrid calibration-control pathway was implemented directly inside QuantLib's Heston DAX calibration test and evaluated under hostile initialization and held-out volatility-surface validation.

That distinction matters. A method can be known in the literature but still not be integrated into a mature library's default test path, validation harness, or source-level workflow.

## Why it was not already the obvious default

A robust hybrid path is not automatically a good default for every calibration run.

Compared with local LM, it adds:

- more runtime
- more control parameters
- randomness or seed sensitivity
- parameter bounds
- fallback behavior
- additional telemetry and validation logic

LM is fast and reasonable when the initial guess is already near a good solution. The hybrid path is most valuable under stress: hostile starting parameters, nonconvex calibration geometry, and held-out validation.

So this project treats the hybrid path as a stress-mode calibration control, not as a universal replacement for ordinary LM calibration.

## What is distinctive here

The distinctive part of this project is not merely using PSO.

The distinctive part is the source-level QuantLib experiment:

- adding hostile Heston initialization regimes
- adding held-out volatility-surface splits
- adding bounded hybrid PSO-to-LM calibration
- comparing LM, weak hybrid controls, a selected hybrid control, and a brute-force hybrid control
- reporting held-out error, all-surface error, runtime, and avoided pricing-error proxy
- packaging the public patch, scripts, CSVs, and plots for review

## Interpretation

The result suggests that the selected hybrid control was appropriate for this calibration landscape.

LM and weak hybrid controls remained in the high-error region under hostile initialization. The selected hybrid recovered the low-error held-out solution, matching the brute-force hybrid control's error quality while running faster.

A fair summary is:

Hybrid global-local Heston calibration is a known method class. This repository shows a selected version of that method class integrated directly into QuantLib and validated under hostile held-out calibration stress.

## Current limitation and next dataset

This repository currently reports calibration robustness and alpha-proxy evidence. It does not claim live or historical trading alpha.

A stronger live-alpha-style trading dataset is planned and will be added after the data layer is ready. That future layer should use dated option-surface snapshots, information-available-at-time calibration, transaction costs, and out-of-sample PnL or hedge-error scoring.

Status: data pending.

## Claim boundary

This does not prove live trading alpha.

It does not prove that this control is universally best for all Heston calibration problems.

It does show that, in this QuantLib stress-test setting, the selected calibration pathway found a robust low-error solution where local and weak controls failed.
