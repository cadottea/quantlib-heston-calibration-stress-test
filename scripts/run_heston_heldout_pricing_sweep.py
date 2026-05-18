#!/usr/bin/env python3
"""
run_heston_heldout_pricing_sweep.py

Purpose
-------
Run a CSV-producing held-out Heston DAX pricing validation sweep.

This compares LM, Selected HYBRID_PSO_LM, and DUMB_STRONG HYBRID_PSO_LM
under hostile initialization across several train/held-out helper splits.

Usage
-----
python run_heston_heldout_pricing_sweep.py

ETA
---
Small default sweep: roughly 15-25 minutes on the current MacBook Air.

Outputs
-------
quantlib_heston_heldout_pricing_outputs/
    heston_heldout_pricing_summary.csv
    stdout/stderr files for every run
"""

from __future__ import annotations

import csv
import os
import re
import subprocess
import time
from pathlib import Path
from statistics import mean

BIN = Path("quantlib_eq_pull_sandbox_calibration_import_20260507_134224/build/test-suite/quantlib-test-suite")
TEST = "QuantLibTests/HestonModelTests/testDAXCalibration"
OUTDIR = Path("quantlib_heston_heldout_pricing_outputs")
CSV_OUT = OUTDIR / "heston_heldout_pricing_summary.csv"

INIT_REGIMES = ["BAD_LOW_VOL"]
SPLITS = [
    "MATURITY_EVEN_HELDOUT",
    "STRIKE_EVEN_HELDOUT",
    "CHECKERBOARD_HELDOUT",
]
SEEDS = [127]

CONFIGS = [
    {
        "label": "LM",
        "optimizer": "LM",
        "agents": None,
        "k": None,
        "threshold": None,
        "levy_alpha": None,
        "c1": None,
        "c2": None,
    },
    {
        "label": "HCTRL_SELECTED",
        "optimizer": "HYBRID_PSO_LM",
        "agents": 30,
        "k": 10,
        "threshold": 50,
        "levy_alpha": 1.2,
        "c1": 1.7,
        "c2": 2.5,
    },
    {
        "label": "DUMB_STRONG",
        "optimizer": "HYBRID_PSO_LM",
        "agents": 30,
        "k": 10,
        "threshold": 50,
        "levy_alpha": 1.8,
        "c1": 2.8,
        "c2": 2.8,
    },
]

HELDOUT_RE = re.compile(
    r"HCTRL_HESTON_DAX_HELDOUT_STATS\s+"
    r"optimizer=(?P<optimizer>\S+)\s+"
    r"split=(?P<split>\S+)\s+"
    r"engine=(?P<engine>\S+)\s+"
    r"train_helpers=(?P<train_helpers>\d+)\s+"
    r"heldout_helpers=(?P<heldout_helpers>\d+)\s+"
    r"all_helpers=(?P<all_helpers>\d+)\s+"
    r"train_sse=(?P<train_sse>\S+)\s+"
    r"heldout_sse=(?P<heldout_sse>\S+)\s+"
    r"all_sse=(?P<all_sse>\S+)\s+"
    r"params=(?P<params>.+)"
)

STAGE_RE = re.compile(
    r"HCTRL_HESTON_DAX_STAGE\s+"
    r"optimizer=(?P<optimizer>\S+)\s+"
    r"stage=(?P<stage>\S+)\s+"
    r"engine=(?P<engine>\S+)\s+"
    r"function_evaluations=(?P<function_evaluations>\d+)\s+"
    r"end_criteria=(?P<end_criteria>\S+)\s+"
    r"params=(?P<params>.+)"
)

FAIL_RE = re.compile(
    r"HCTRL_HESTON_DAX_FAIL\s+"
    r"optimizer=(?P<optimizer>\S+)\s+"
    r"engine=(?P<engine>\S+)\s+"
    r"params=(?P<params>.*?)\s+"
    r"error=\"(?P<error>.*)\""
)

def safe_float(raw: str) -> float | None:
    try:
        return float(raw)
    except Exception:
        return None

def run_one(config: dict, split: str, init_regime: str, seed: int, index: int, total: int, started: float) -> list[dict]:
    label = config["label"]
    stem = f"{index:03d}_{label}_{split}_{init_regime}_seed{seed}"
    stdout_path = OUTDIR / f"{stem}_stdout.txt"
    stderr_path = OUTDIR / f"{stem}_stderr.txt"

    env = os.environ.copy()
    env.update({
        "HCTRL_HESTON_HELDOUT_SPLIT": split,
        "HCTRL_HESTON_INIT_REGIME": init_regime,
        "HCTRL_QUANTLIB_CALIBRATION_OPTIMIZER": config["optimizer"],
        "HCTRL_QUANTLIB_SEED": str(seed),
    })

    if config["optimizer"] == "HYBRID_PSO_LM":
        env.update({
            "HCTRL_QUANTLIB_CALIBRATION_PSO_AGENTS": str(config["agents"]),
            "HCTRL_QUANTLIB_CALIBRATION_PSO_K": str(config["k"]),
            "HCTRL_QUANTLIB_CALIBRATION_PSO_THRESHOLD": str(config["threshold"]),
            "HCTRL_QUANTLIB_CALIBRATION_PSO_LEVY_ALPHA": str(config["levy_alpha"]),
            "HCTRL_QUANTLIB_CALIBRATION_PSO_C1": str(config["c1"]),
            "HCTRL_QUANTLIB_CALIBRATION_PSO_C2": str(config["c2"]),
        })

    run_start = time.time()
    print("=" * 80)
    print(f"[{index}/{total}] label={label} split={split} init={init_regime} seed={seed}")
    print("ETA for this run:", "<5s" if label == "LM" else ("60-100s" if label == "HCTRL_SELECTED" else "2-7m"))

    proc = subprocess.run(
        [str(BIN), f"--run_test={TEST}"],
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    elapsed = time.time() - run_start
    stdout_path.write_text(proc.stdout, encoding="utf-8")
    stderr_path.write_text(proc.stderr, encoding="utf-8")

    combined = proc.stdout + "\n" + proc.stderr
    heldout_rows = list(HELDOUT_RE.finditer(combined))
    stages = list(STAGE_RE.finditer(combined))
    fails = list(FAIL_RE.finditer(combined))

    stage_by_engine: dict[tuple[str, str], dict] = {}
    for m in stages:
        stage_by_engine[(m.group("engine"), m.group("stage"))] = {
            "function_evaluations": int(m.group("function_evaluations")),
            "end_criteria": m.group("end_criteria"),
            "params": m.group("params").strip(),
        }

    fail_by_engine = {m.group("engine"): m.group("error") for m in fails}

    rows = []
    for m in heldout_rows:
        engine = m.group("engine")
        train_sse = safe_float(m.group("train_sse"))
        heldout_sse = safe_float(m.group("heldout_sse"))
        all_sse = safe_float(m.group("all_sse"))
        pso_stage = stage_by_engine.get((engine, "PSO_WARM_START"), {})
        lm_stage = stage_by_engine.get((engine, "LM_REFINEMENT"), {})
        fallback_stage = stage_by_engine.get((engine, "LM_FALLBACK"), {})

        rows.append({
            "config_label": label,
            "optimizer": config["optimizer"],
            "split": split,
            "init_regime": init_regime,
            "seed": seed,
            "engine": engine,
            "train_helpers": int(m.group("train_helpers")),
            "heldout_helpers": int(m.group("heldout_helpers")),
            "all_helpers": int(m.group("all_helpers")),
            "train_sse": train_sse,
            "heldout_sse": heldout_sse,
            "all_sse": all_sse,
            "process_returncode": proc.returncode,
            "run_elapsed_seconds": elapsed,
            "pso_function_evaluations": pso_stage.get("function_evaluations"),
            "pso_end_criteria": pso_stage.get("end_criteria"),
            "lm_refinement_function_evaluations": lm_stage.get("function_evaluations"),
            "lm_refinement_end_criteria": lm_stage.get("end_criteria"),
            "fallback_function_evaluations": fallback_stage.get("function_evaluations"),
            "fallback_end_criteria": fallback_stage.get("end_criteria"),
            "had_fail_line": engine in fail_by_engine,
            "fail_error": fail_by_engine.get(engine, ""),
            "final_params": m.group("params").strip(),
            "stdout_file": str(stdout_path),
            "stderr_file": str(stderr_path),
            "agents": config["agents"],
            "k": config["k"],
            "threshold": config["threshold"],
            "levy_alpha": config["levy_alpha"],
            "c1": config["c1"],
            "c2": config["c2"],
        })

    if not rows:
        rows.append({
            "config_label": label,
            "optimizer": config["optimizer"],
            "split": split,
            "init_regime": init_regime,
            "seed": seed,
            "engine": "NONE",
            "train_helpers": None,
            "heldout_helpers": None,
            "all_helpers": None,
            "train_sse": None,
            "heldout_sse": None,
            "all_sse": None,
            "process_returncode": proc.returncode,
            "run_elapsed_seconds": elapsed,
            "pso_function_evaluations": None,
            "pso_end_criteria": "",
            "lm_refinement_function_evaluations": None,
            "lm_refinement_end_criteria": "",
            "fallback_function_evaluations": None,
            "fallback_end_criteria": "",
            "had_fail_line": bool(fails),
            "fail_error": "; ".join(m.group("error") for m in fails),
            "final_params": "",
            "stdout_file": str(stdout_path),
            "stderr_file": str(stderr_path),
            "agents": config["agents"],
            "k": config["k"],
            "threshold": config["threshold"],
            "levy_alpha": config["levy_alpha"],
            "c1": config["c1"],
            "c2": config["c2"],
        })

    done = index
    total_elapsed = time.time() - started
    avg = total_elapsed / done
    eta = avg * (total - done)

    print(f"elapsed={elapsed:.2f}s rows={len(rows)} returncode={proc.returncode} eta_remaining={eta/60:.1f}m")
    for r in rows:
        print(
            f"engine={r['engine']} train_sse={r['train_sse']} "
            f"heldout_sse={r['heldout_sse']} all_sse={r['all_sse']}"
        )

    return rows

def main() -> int:
    if not BIN.exists():
        raise SystemExit(f"Missing QuantLib binary: {BIN}")

    OUTDIR.mkdir(parents=True, exist_ok=True)

    jobs = []
    for split in SPLITS:
        for config in CONFIGS:
            for init_regime in INIT_REGIMES:
                for seed in SEEDS:
                    jobs.append((config, split, init_regime, seed))

    print("Heston held-out pricing sweep")
    print(f"binary={BIN}")
    print(f"test={TEST}")
    print(f"jobs={len(jobs)}")
    print(f"expected rows={len(jobs) * 3}")
    print(f"estimated total ETA=15-25m")
    print(f"csv={CSV_OUT}")

    started = time.time()
    all_rows = []
    for i, (config, split, init_regime, seed) in enumerate(jobs, start=1):
        all_rows.extend(run_one(config, split, init_regime, seed, i, len(jobs), started))

    fieldnames = [
        "config_label",
        "optimizer",
        "split",
        "init_regime",
        "seed",
        "engine",
        "train_helpers",
        "heldout_helpers",
        "all_helpers",
        "train_sse",
        "heldout_sse",
        "all_sse",
        "process_returncode",
        "run_elapsed_seconds",
        "pso_function_evaluations",
        "pso_end_criteria",
        "lm_refinement_function_evaluations",
        "lm_refinement_end_criteria",
        "fallback_function_evaluations",
        "fallback_end_criteria",
        "had_fail_line",
        "fail_error",
        "final_params",
        "stdout_file",
        "stderr_file",
        "agents",
        "k",
        "threshold",
        "levy_alpha",
        "c1",
        "c2",
    ]

    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    total_elapsed = time.time() - started
    print("=" * 80)
    print("DONE")
    print(f"rows={len(all_rows)}")
    print(f"csv={CSV_OUT}")
    print(f"elapsed={total_elapsed/60:.2f}m")

    print("=" * 80)
    print("SUMMARY BY CONFIG")
    by_config = {}
    for r in all_rows:
        by_config.setdefault(r["config_label"], []).append(r)

    for label, rows in by_config.items():
        valid_heldout = [r["heldout_sse"] for r in rows if isinstance(r["heldout_sse"], float)]
        valid_all = [r["all_sse"] for r in rows if isinstance(r["all_sse"], float)]
        print(
            f"{label}: rows={len(rows)} "
            f"mean_heldout_sse={mean(valid_heldout) if valid_heldout else None} "
            f"mean_all_sse={mean(valid_all) if valid_all else None} "
            f"mean_runtime={mean(r['run_elapsed_seconds'] for r in rows):.2f}s"
        )

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
