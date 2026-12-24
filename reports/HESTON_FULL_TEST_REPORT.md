# Full public Heston calibration stress test

## Scope

This study examines calibration of the fixed QuantLib DAX option-volatility surface. Held-out error is evaluated on withheld helpers from that surface. QuantLib uses implied-volatility calibration errors scaled by 100; SSE is squared volatility-percentage-point error, and RMSE is measured in volatility percentage points, rather than option-price dollars. The benchmark is not an independent market-period or trading-profit test.

## Public evidence and numerical stop checks

The historical 90-job sweep reported mean held-out SSE of 893690.033 for plain LM, 244.743 for Selected and 244.742 for the brute-force hybrid. The square root of the first two means' ratio is 60.4280. The public runtime ratio was 2.34. These are historical targets, not new measurements.

An independently checked surviving public table contains 27 engine rows from nine process jobs, covering three splits, one hostile start and one seed. Its mean held-out SSE values are 52124.511111, 244.743333 and 244.742000 for LM, Selected and brute force respectively. Its mean per-engine RMSE values are 31.264546, 1.991370 and 1.991363; its ratio of mean runtimes for brute force to Selected is 2.386276. This smaller table is not the historical 90-job sweep. Its pooled RMSE values are 31.262351, 2.142181 and 2.142175 respectively. The permanent arithmetic replay is `scripts/replay_public_heston_table.py`; its CSV output is `reproduction/public_arithmetic_reproduction.csv` (SHA-256 `116be1b7ffcec6e9447e51fdd396ba5af3dfec92deea7ce105f8c017bc625e4a`).

- **Default upstream calibration: PASS.** Receipt SHA-256 `3192db188d2f5526e47c2a0b78f25370d40f6e7a83983a9437ce1b01daabe0b2`. Default all-surface SSE by engine: AnalyticHestonEngine: 177.233000; COSHestonEngine: 177.174000; ExponentialFittingHestonEngine: 177.233000. Upstream reference: 177.2, tolerance 1.0.
- **Historical 90-job numerical sweep: PASS.** Receipt SHA-256 `4246f380ed7ca3de88ace0fcf3e4af51c4f6be49fb2b304fefa0bff866dd87f1`. Reproduced mean held-out SSE: LM: 893690.033 (target 893690.033) [18 jobs, 54 engine rows]; SELECTED: 244.743 (target 244.743) [18 jobs, 54 engine rows]; BRUTE: 244.742 (target 244.742) [18 jobs, 54 engine rows]; WEAK: 893690.033 [18 jobs, 54 engine rows]; LOWPHI: 893690.033 [18 jobs, 54 engine rows].

The executable reproduction gives a 60.4280-fold reduction in the square root of mean held-out SSE, and a 53.1375-fold ratio of mean per-engine RMSE. The observed brute-force/Selected ratio of mean runtimes is 2.5391; timing depends on machine load.
The historical run retained 1 incomplete execution attempt(s), including 1 timeout(s). A timeout-only retry increased the external process allowance from 1,200 to 3,600 seconds without altering calibration inputs or optimizer stopping criteria. Incomplete attempts do not enter accepted numerical means or completed-job timing means.
Direct public-table overlap: 27/27 engine records matched, with 81/81 recorded SSE values reproduced exactly. Evidence: `reproduction/public_overlap_diagnostic_20261222-100519.csv`.
Instrumentation equivalence passed for LM, Selected and brute force across all three pricing engines in the maturity-even held-out, low-volatility hostile-start case, seed 127. All emitted legacy SSE values matched the original executable exactly in this validation case. Objective starts across the three engines were LM: 115, Selected: 45,993, Brute: 108,244. These counts concern the equivalence pilot only, not the full comparative study.
Instrumented executable SHA-256: `39bf490078e8a37894e730babac88cba7282b7b1b23a77134bda2105e9fde1f0`; instrumentation receipt SHA-256: `ccd87b093ceebeffe9a0c0494732eb7f82d0aea7b3b0611d628d0d9a987d0015`.
The comparative execution record contains 1 external interruption(s). Completed checkpoints were retained and incomplete attempts were excluded or restarted without changing the registered calibration protocol. Host restarts and shared-machine contention affect elapsed-time interpretation. Event details: `reproduction/comparative_execution_interruptions.csv`.

## Authenticated public inputs

| File | Version | SHA-256 | Source |
|---|---|---|---|
| quantlib_upstream.tar.gz | `fedf402ab8423d027468757c110259e2d7a9c8cd` | `1e9d43049e88fae72bd14b34e5d2a603170bc1bbdb5eef81e026d25320bb03d4` | https://codeload.github.com/lballabio/QuantLib/tar.gz/fedf402ab8423d027468757c110259e2d7a9c8cd |
| public_commit.json | `2e986bb` | `cf692a31700b369e0bf7686955b5661f8a934771d599a82281a296488767e47c` | https://api.github.com/repos/cadottea/quantlib-heston-calibration-stress-test/commits/2e986bb |
| quantlib_heston_public_patch_hestonmodel.diff | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `27a0ae821a22835178506d42a1135926b97cc368c1e115f4d562657a0202542b` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/patches/quantlib_heston_public_patch_hestonmodel.diff |
| run_heston_heldout_pricing_sweep.py | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `ffe3ad4808049f4c63e1f874f5fad562fad496cf2c14563f6906e400346df09b` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/scripts/run_heston_heldout_pricing_sweep.py |
| aggregate_heldout_summary.csv | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `27427ff2e1f71efd7ff68ec06a028881dd31946ace2285fb8d59dd45f89f8181` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/data/aggregate_heldout_summary.csv |
| heston_heldout_pricing_summary.csv | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `b7c751bc3aa11ad0df537d690e46e2acdc75bec9c75de9d18a0a57e8b8ea19c9` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/data/heston_heldout_pricing_summary.csv |
| heston_alpha_proxy_summary.csv | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `1ae590b659013f3795fe4894f34277ea1bb4091356da2c1cec4509f56b1253f3` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/data/heston_alpha_proxy_summary.csv |
| sequential_alpha_rows.csv | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `2350d949c3697d3d03ae82ac8e6c11ad991a6e654efd7f0379126f4d2a8e63f3` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/data/sequential_alpha_rows.csv |
| sequential_alpha_summary.csv | `2e986bbeb60f3c989a11fab15116c44b421c4406` | `9fb24ddb63dd7ad104dc9997a6e1468f3750430003ebc41ee56f6c4053669872` | https://raw.githubusercontent.com/cadottea/quantlib-heston-calibration-stress-test/2e986bbeb60f3c989a11fab15116c44b421c4406/data/sequential_alpha_summary.csv |

Authenticated upstream files matched: 2929.

The actual compiler, operating system, architecture, release flags and compiled library hash are recorded (machine hostname removed for publication) in `reproduction/build_environment.csv` (SHA-256 `409ac3e92d697a80123e006c856bab9812e46423ec925ed5709e560c290dd044`).

## Experimental design

- Three held-out splits, two hostile-start strata and three seeds.
- Five interleaved repetitions per cell of each original hybrid.
- Native DifferentialEvolution with 30 population members and the same global iteration limits as Selected, native remaining defaults, and initialization projected into the published box; followed by bounded LM.
- Standard constriction PSO with both coefficients equal to 2.05.
- Uniform-box random LM with 200 starts in each cell: 3,600 starts total.
- Plain LM uses the same native Heston model constraints as the published plain-LM baseline. Random initial parameters are sampled uniformly inside the published box; plain LM is not additionally confined to that box during optimization. The normal hybrid refinement retains the published box constraint. Thus this comparison tests the published LM algorithm with better initialization, rather than changing its optimization constraints.
- Matched-budget restarts use the median measured runtime of each original hybrid in the corresponding cell, with a common deterministic proposal stream. Only completed jobs within the deadline are eligible. Winners minimize training SSE.
- Success means held-out SSE within 1% of the minimum finite held-out SSE found for that split and pricing engine. Missing and invalid outcomes count as failures.
- Objective starts and completions are counted independently of native counters by instrumenting the first and last training helper in each objective traversal. Held-out and post-fit scoring calls are excluded from this count. Non-budget-constrained comparative jobs have a 3,600-second external execution allowance; matched-budget restarts retain the measured hybrid wall-clock deadline. Interrupted calls with missing telemetry are retained, with known totals reported as lower bounds rather than exact counts.

## Comparative results

Errors are means over finite engine outcomes. Success shares use all attempted engine outcomes. Pooled RMSE is the square root of total finite held-out SSE divided by the corresponding number of held-out helpers. Runtime is measured once per process job, not once per engine. The job runtime context records CPU time and observed system load. Fallback outcomes and incomplete objective counts are retained separately in the aggregate metrics; successful fitting after fallback is not attributed to successful completion of the intended hybrid stages.

| Configuration | Finite / attempted | Mean held-out SSE | Mean held-out RMSE | Pooled held-out RMSE | Mean all-surface SSE | Success share | Median runtime (s) | Runtime IQR (s) | Runtime range (s) | Fallback engine rows |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Selected | 270/270 | 244.743 | 1.99137 | 2.14218 | 298.005 | 100.000% | 141.534 | 68.297–228.087 | 41.7346–727.567 | 0 |
| Brute | 270/270 | 244.742 | 1.99137 | 2.14218 | 298.004 | 100.000% | 374.204 | 145.548–618.989 | 97.1312–1554.29 | 0 |
| LM | 54/54 | 893690 | 105.816 | 129.448 | 1.74913e+06 | 0.000% | 0.663252 | 0.491836–1.33433 | 0.180177–4.04476 | 0 |
| DE_LM | 54/54 | 259.113 | 2.06015 | 2.20417 | 326.306 | 94.444% | 73.2984 | 39.2743–117.994 | 31.4634–381.307 | 0 |
| Standard_PSO | 54/54 | 244.743 | 1.99137 | 2.14218 | 298.005 | 100.000% | 111.044 | 63.6043–250.124 | 40.9276–566.258 | 0 |
| Random_LM | 10741/10800 | 24621.7 | 12.1887 | 21.4852 | 49855.6 | 67.981% | 0.337007 | 0.259663–0.420633 | 0.100635–3.95745 | 0 |
| LM_budget_Selected | 54/54 | 244.743 | 1.99137 | 2.14218 | 298.005 | 100.000% | 151.605 | 68.7574–225.142 | 49.0058–553.89 | 0 |
| LM_budget_Brute | 54/54 | 244.743 | 1.99137 | 2.14218 | 298.005 | 100.000% | 411.47 | 152.036–564.738 | 126.608–957.595 | 0 |

## Performance by holdout split and initialization

Each group includes all three registered seeds and uses the same full-study success references. Mean errors use valid engine outcomes; the success denominator includes every registered engine outcome. Timing and evaluation summaries count each process-level registered trial once.

| Holdout split | Initial regime | Configuration | Successful / attempted | Success share | Mean held-out SSE | Median wall seconds | Median complete-count objective starts | Incomplete-count trials |
|---|---|---|---:|---:|---:|---:|---:|---:|
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | Brute | 45/45 | 100.000% | 100.462 | 140.529 | 108366 | 0 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | DE_LM | 6/9 | 66.667% | 186.685 | 35.6858 | 29190 | 0 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | LM | 0/9 | 0.000% | 1.69929e+06 | 0.667874 | 378 | 0 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | LM_budget_Brute | 9/9 | 100.000% | 100.463 | 138.054 | 107666 | 1 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | LM_budget_Selected | 9/9 | 100.000% | 100.463 | 52.7293 | Unavailable | 3 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | Random_LM | 1300/1800 | 72.222% | 19447.6 | 0.376555 | 375 | 0 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | Selected | 45/45 | 100.000% | 100.463 | 53.4909 | 41223 | 0 |
| CHECKERBOARD_HELDOUT | BAD_HIGH_VOL | Standard_PSO | 9/9 | 100.000% | 100.463 | 46.4753 | 47823 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | Brute | 45/45 | 100.000% | 100.462 | 144.925 | 108366 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | DE_LM | 9/9 | 100.000% | 100.462 | 41.3658 | 28863 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | LM | 0/9 | 0.000% | 49419.3 | 0.191353 | 118 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | LM_budget_Brute | 9/9 | 100.000% | 100.463 | 142.475 | Unavailable | 3 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | LM_budget_Selected | 9/9 | 100.000% | 100.463 | 68.5819 | Unavailable | 3 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | Random_LM | 1327/1800 | 73.722% | 20189.7 | 0.350976 | 361 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | Selected | 45/45 | 100.000% | 100.463 | 65.3677 | 41223 | 0 |
| CHECKERBOARD_HELDOUT | BAD_LOW_VOL | Standard_PSO | 9/9 | 100.000% | 100.463 | 64.8242 | 47823 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | Brute | 45/45 | 100.000% | 521.063 | 648.339 | 108244 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | DE_LM | 9/9 | 100.000% | 521.063 | 118.797 | 29049 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | LM | 0/9 | 0.000% | 1.67774e+06 | 1.41716 | 357 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | LM_budget_Brute | 9/9 | 100.000% | 521.065 | 952.383 | Unavailable | 3 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | LM_budget_Selected | 9/9 | 100.000% | 521.065 | 357.322 | Unavailable | 3 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | Random_LM | 1085/1800 | 60.278% | 30632.9 | 0.3232 | 315 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | Selected | 45/45 | 100.000% | 521.065 | 357.294 | 50043 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_HIGH_VOL | Standard_PSO | 9/9 | 100.000% | 521.065 | 315.9 | 53163 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | Brute | 45/45 | 100.000% | 521.063 | 442.884 | 108244 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | DE_LM | 9/9 | 100.000% | 521.064 | 112.82 | 28908 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | LM | 0/9 | 0.000% | 54358.7 | 0.658631 | 115 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | LM_budget_Brute | 9/9 | 100.000% | 521.065 | 442.893 | Unavailable | 3 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | LM_budget_Selected | 9/9 | 100.000% | 521.065 | 162.767 | Unavailable | 3 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | Random_LM | 976/1800 | 54.222% | 35427.8 | 0.315004 | 321 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | Selected | 45/45 | 100.000% | 521.065 | 162.756 | 50043 | 0 |
| MATURITY_EVEN_HELDOUT | BAD_LOW_VOL | Standard_PSO | 9/9 | 100.000% | 521.065 | 224.362 | 53163 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | Brute | 45/45 | 100.000% | 112.702 | 380.054 | 108296 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | DE_LM | 9/9 | 100.000% | 112.702 | 85.5267 | 29208 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | LM | 0/9 | 0.000% | 1.82874e+06 | 1.42058 | 359 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | LM_budget_Brute | 9/9 | 100.000% | 112.702 | 380.046 | 116994 | 2 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | LM_budget_Selected | 9/9 | 100.000% | 112.702 | 131.884 | Unavailable | 3 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | Random_LM | 1350/1800 | 75.000% | 18714 | 0.319959 | 345 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | Selected | 45/45 | 100.000% | 112.702 | 138.551 | 41943 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_HIGH_VOL | Standard_PSO | 9/9 | 100.000% | 112.702 | 142.387 | 45903 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | Brute | 45/45 | 100.000% | 112.702 | 651.149 | 108296 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | DE_LM | 9/9 | 100.000% | 112.702 | 206.154 | 28911 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | LM | 0/9 | 0.000% | 52595.5 | 0.887729 | 106 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | LM_budget_Brute | 9/9 | 100.000% | 112.702 | 671.481 | Unavailable | 3 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | LM_budget_Selected | 9/9 | 100.000% | 112.702 | 217.632 | Unavailable | 3 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | Random_LM | 1304/1800 | 72.444% | 23449.6 | 0.318801 | 349.5 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | Selected | 45/45 | 100.000% | 112.702 | 217.619 | 41943 | 0 |
| STRIKE_EVEN_HELDOUT | BAD_LOW_VOL | Standard_PSO | 9/9 | 100.000% | 112.702 | 258.712 | 45903 | 0 |

## Function evaluations

| Configuration | Median objective starts, complete-count jobs | Known objective starts, all jobs | Jobs with incomplete counts |
|---|---:|---:|---:|
| Selected | 43263 | 4.09437e+06 | 0 |
| Brute | 108291 | 9.74579e+06 | 0 |
| LM | 237.5 | 4299 | 0 |
| DE_LM | 28980 | 521839 | 0 |
| Standard_PSO | 49263 | 870474 | 0 |
| Random_LM | 350 | 1.32728e+06 | 0 |
| LM_budget_Selected | Unavailable | 886676 | 18 |
| LM_budget_Brute | 116994 | 2.2218e+06 | 15 |

## Random-start failure frequency

| Scope | Failed / attempted | Failure share |
|---|---:|---:|
| N8QuantLib15COSHestonEngineE | 1215/3600 | 33.750% |
| N8QuantLib20AnalyticHestonEngineE | 1124/3600 | 31.222% |
| N8QuantLib30ExponentialFittingHestonEngineE | 1119/3600 | 31.083% |
| at_least_one_engine_failed | 1231/3600 | 34.194% |
| all_three_engines_failed | 1087/3600 | 30.194% |

## Runtime variability

The ratio of mean runtimes (brute force / Selected) is 2.480983, the direct statistic to compare with the historical 2.34 speed ratio. The ratio of the two overall runtime medians is 2.643909. Both use all five registered repetitions per cell.
Within each fixed split, hostile start and seed, the following summarizes variation across five repeated executions:

| Hybrid | Median within-cell runtime CV | Median within-cell max/min runtime | Largest within-cell max/min runtime |
|---|---:|---:|---:|
| Selected | 21.28% | 1.6928 | 4.3064 |
| Brute force | 18.11% | 1.5440 | 4.7471 |

These repeat-to-repeat measures are distinct from the variation between calibration cells.

### CPU time and system load

| Hybrid | Mean child CPU seconds | Median child CPU seconds | Median CPU/wall ratio | Median endpoint load | Maximum endpoint load |
|---|---:|---:|---:|---:|---:|
| Selected | 96.7071 | 104.119 | 0.757048 | 11.1985 | 58.9658 |
| Brute force | 231.483 | 270.795 | 0.728168 | 13.3342 | 58.9658 |

The brute-force/Selected ratio of mean child CPU times is 2.3936. CPU time is a secondary diagnostic, not a replacement for elapsed-time measurements. System load is sampled immediately before and after each job, not continuously. Shared-machine contention can affect both observed wall-clock speed and the number of LM restarts completed before a fixed deadline.
Across 18 cells, the median of the paired ratios of brute-force to Selected median runtime is 2.55917. The range is 1.72918–3.08547, the interquartile interval is 2.32659–2.71544, and the mean is 2.52337. Compare these cell-level ratios with the historical claim of 2.34. These are descriptive measurements on one computer, not independent market samples.

## Answers to the benchmark questions

- **LM_budget_Selected:** success share 100.000%, compared with 100.000% for Selected; mean held-out SSE 244.743 versus 244.743.
- **LM_budget_Brute:** success share 100.000%, compared with 100.000% for Selected; mean held-out SSE 244.743 versus 244.743.
- **DE_LM:** success share 94.444%, compared with 100.000% for Selected; mean held-out SSE 259.113 versus 244.743.
- **Standard_PSO:** success share 100.000%, compared with 100.000% for Selected; mean held-out SSE 244.743 versus 244.743.
- The full random-start failure frequencies appear above, including the fraction of starts failing on at least one engine.
- The paired runtime distribution above describes the observed spread behind the historical speed comparison.

## Result files

- `reproduction/comparative_summary_20261221/accepted_measurement_provenance.csv` — SHA-256 `dc6d6621be80f0a2e0169ecf15aaa67cd8bcc191428f94f512b2e878f19c843c`.
- `reproduction/comparative_summary_20261221/aggregate_metrics.csv` — SHA-256 `904a26ce9349c3c132001df3b8a3b282e2e5c19655326b1cfadeb65a4bfc0be2`.
- `reproduction/comparative_summary_20261221/best_heldout_references.csv` — SHA-256 `f2fb152710361356505e4e7432834d9ba933dc7529cebb9f101398335f825210`.
- `reproduction/comparative_summary_20261221/engine_outcomes.csv` — SHA-256 `dd8b4604cb80094ad0ce50122c106d6aad46e8c72f86328f0b86b1b6ddbff47e`.
- `reproduction/comparative_summary_20261221/job_runtime_context.csv` — SHA-256 `e7c2407f00331497dae9a4a7270eec5cfcc55cd5d41fd42db65654404270ec66`.
- `reproduction/comparative_summary_20261221/objective_evaluation_totals.csv` — SHA-256 `e88cda8abb24374c4364a6dcccf3849225c5fbff9eaf23d41ef1fb59ae9aa915`.
- `reproduction/comparative_summary_20261221/paired_runtime_cells.csv` — SHA-256 `e3e8b44420a64b39de680ab2636bc8c359ee9b16d97d583e9b38d1bd4916e62d`.
- `reproduction/comparative_summary_20261221/paired_runtime_ratio_summary.csv` — SHA-256 `057aef075e921fa84e4562a0365b865dda8980bb60489a00176c4103c9c8ed56`.
- `reproduction/comparative_summary_20261221/random_start_failure_shares.csv` — SHA-256 `5377b5aa45ecd5aa866b2cba5df22b9feaa92ab43f12956d4f1258632e55f8fc`.

## Completed maturity-even split comparison

The six audited cells cover both hostile initialization regimes and all three registered seeds for one of the three held-out splits. The other splits and the separate random-start success-frequency study are evaluated in the full-study tables when available.

| Configuration | Low-vol mean SSE | High-vol mean SSE | Both regimes mean SSE | Median cell wall (s) | Median cell CPU (s) | Median known objective starts |
|---|---:|---:|---:|---:|---:|---:|
| LM | 54358.705314 | 1677741.246269 | 866049.975791 | 0.872 | 0.423 | 236.0 |
| Selected | 521.065394 | 521.065394 | 521.065394 | 230.701 | 130.359 | 50,043.0 |
| Brute | 521.063478 | 521.063478 | 521.063478 | 545.768 | 289.490 | 108,244.0 |
| LM_budget_Selected | 521.064757 | 521.065190 | 521.064974 | 230.731 | 122.694 | At least 42,858.5 |
| LM_budget_Brute | 521.065191 | 521.065225 | 521.065208 | 545.871 | 292.503 | At least 103,727.5 |
| DE_LM | 521.064469 | 521.063385 | 521.063927 | 115.808 | 80.020 | 28,978.5 |
| Standard_PSO | 521.065428 | 521.065428 | 521.065428 | 270.131 | 142.023 | 53,163.0 |

Across these six cells, the alternative global optimizers and both matched-budget restart configurations recovered essentially the same held-out fit as Selected. Differential Evolution used fewer objective starts and had a lower observed median cell runtime. The results describe one fixed market surface and held-out split, not independent market datasets.

Runtime and objective summaries are medians of cell-level summaries rather than pooled job medians. The Selected-budget and brute-budget restart experiments have 13 and 11 engine outcomes with missing objective counts, respectively, across their attempted restarts; known counts therefore provide lower bounds.

| Brute / Selected paired ratio | Median | Minimum | Maximum |
|---|---:|---:|---:|
| Wall time | 2.433 | 1.729 | 2.721 |
| Child CPU time | 2.209 | 1.886 | 2.360 |
| Objective evaluations | 2.163 | 1.964 | 2.353 |

The paired timing ratios compare cell medians, each based on five repetitions per hybrid. Shared-machine load varies. Same-seed hybrid fits across hostile regimes are not independent swarm searches.

Summary evidence: `reproduction/maturity_even_completed_split_summary_20261222-215653.csv` (SHA-256 `f6ae6fbae2cc750663e0cfa2129adafa4cc6d228618ac3ac04b6ab08601bb16d`).
Paired timing evidence: `reproduction/maturity_even_paired_timing_20261222-215653.csv` (SHA-256 `efd9d44191647798cff84f8562e9d58e15bfc4c40a4c68c96e0ee88c0b57b4c5`).
Reproduce this descriptive synthesis after the first six cells have been audited with `python3 scripts/fixes1_completed_maturity_split_summary.py`.


## Completed strike-even low-volatility comparison

These three cells cover all registered seeds for the strike-even held-out split under low-volatility hostile initialization.

| Configuration | Mean held-out SSE | Mean held-out RMSE | Mean all-surface SSE | Median cell wall (s) | Median cell CPU (s) | Median known objective starts |
|---|---:|---:|---:|---:|---:|---:|
| LM | 52595.478527 | 30.639539 | 95094.632480 | 0.888 | 0.270 | 106 |
| Selected | 112.702184 | 1.418640 | 180.632991 | 217.619 | 106.122 | 41,943 |
| Brute | 112.701771 | 1.418637 | 180.632579 | 671.455 | 272.269 | 108,296 |
| LM_budget_Selected | 112.702114 | 1.418639 | 180.632922 | 217.632 | 100.334 | At least 36,558 |
| LM_budget_Brute | 112.702113 | 1.418639 | 180.632920 | 671.481 | 290.631 | At least 109,187 |
| DE_LM | 112.702039 | 1.418639 | 180.632847 | 206.154 | 71.184 | 28,911 |
| Standard_PSO | 112.702183 | 1.418640 | 180.632990 | 258.712 | 119.288 | 45,903 |

Both matched-budget restart methods, Differential Evolution followed by LM, and standard PSO followed by LM recovered essentially the same held-out fit as Selected. Relative to Selected, Differential Evolution required 31.1% fewer median cell objective starts (28,911 versus 41,943).

Across the three paired cell medians, the Brute/Selected wall-time ratio had median 2.999 and range 2.558–3.085. The corresponding CPU-time ratio had median 2.592 and range 2.447–2.773; the objective-start ratio had median 2.582 and range 2.503–2.745.

These are descriptive cell-level summaries for one split and one hostile initialization regime on a fixed market surface. They are not pooled job medians or independent market replications. Five Selected-budget and six brute-budget restart engine outcomes lacked complete objective counts; their reported counts are lower bounds.

Evidence: `reproduction/strike_even_lowvol_three_seed_summary_20261223-024412.csv` (SHA-256 `f59b412817105c463ffb29808da9d94e618379d59709d43634d8c2b2d723def1`).
Reproduce with `python3 scripts/fixes1_strike_lowvol_summary.py`.


## Paired hostile-regime runtime diagnostic

At the maturity-even split and seed 127, compare the five repetitions under low- and high-volatility hostile initialization.

| Hybrid | Low-vol wall median (s) | High-vol wall median (s) | Wall ratio | CPU ratio | Low-vol objective starts | High-vol objective starts | Identical held-out SSE / paired engine outcomes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Selected | 227.636 | 357.294 | 1.56958 | 1.03545 | 45993 | 45993 | 15/15 |
| Brute | 555.412 | 952.358 | 1.71469 | 1.02498 | 108244 | 108244 | 15/15 |

For Selected, the corresponding identical-engine counts for training SSE, held-out SSE, held-out RMSE, all-surface SSE and objective starts are 15, 15, 15, 15, 15, each out of 15.
For Brute, the corresponding identical-engine counts for training SSE, held-out SSE, held-out RMSE, all-surface SSE and objective starts are 15, 15, 15, 15, 15, each out of 15.

Wall times differ substantially despite identical recorded numerical work in this matched subset. CPU times differ much less. The comparison is descriptive; it does not isolate the effect of machine contention.

The authenticated upstream `ql/experimental/math/particleswarmoptimization.cpp` (`ParticleSwarmOptimization::startState`, lines 52–93) initializes particle positions and velocities from a Sobol sequence within the constraint bounds. It does not insert the supplied hostile parameter vector as a starting particle. The public patch supplies the same fixed box for both hostile regimes, and `ql/models/equity/hestonmodel.cpp` assigns positive constraints to theta, kappa, sigma and v0 and a fixed [-1,1] constraint to rho. The optimizer therefore begins from the same swarm for a fixed configuration and split under either hostile regime. Matched split/seed hybrid results must not be interpreted as independent swarm searches merely because the hostile initialization label changes. The registered repeats and all original comparisons are retained.

Evidence: `reproduction/paired_hostile_hybrid_timing_20261222-172851.csv` (SHA-256 `2ed1c976f95defcae88f8346266d63f367cb0a6e67276c4411f448e8fab7eccc`).
Reproduce this additional diagnostic after cells 1 and 4 finish with `python3 scripts/fixes5_compare_paired_hostile_hybrid_timings.py`.

## Reproduction

From the established project directory, run the sequential controller:

```sh
python3 scripts/run_heston_full_study.py
```

For a clean reconstruction in a new contained run directory:

```sh
python3 scripts/rerun_heston_full_study.py --run-name clean_repeat_01
```

Long executions use the experiment scheduler on the same computer.
The controller preserves completed checkpoints, requires the original computer, and stops if either historical numerical gate fails. The source authentication receipt and all retrieved public inputs remain in `reproduction/public_inputs_20261221/`.
