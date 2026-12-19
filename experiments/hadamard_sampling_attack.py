"""Reproducible finite-size experiment for the Hadamard-sampling ML attack.

Example:
    python experiments/hadamard_sampling_attack.py --n 4 5 6 7 8 --trials 200

The splitter's operation is fixed: Hadamard-basis measurement on each copy.
The function is used only by the post-disclosure recipient decoder and by the
simulation to sample exact Born probabilities.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from phantom.attacks import (  # noqa: E402
    fourier_power_spectrum,
    ml_decode_hadamard_outcomes,
    sample_hadamard_outcomes,
    shift_bhattacharyya_overlaps,
)


def run_experiment(
    n_values: list[int], trials: int, multipliers: list[int], seed: int
) -> dict:
    rng = np.random.default_rng(seed)
    results = []

    for n in n_values:
        d = 1 << n
        success_by_t = {n * m: 0 for m in multipliers}
        max_overlaps = []
        fixed_shift_overlaps = []
        average_shift_overlaps = []

        for _ in range(trials):
            f_table = rng.integers(0, 2, size=d, dtype=np.int8)

            def f(y: int, table=f_table) -> int:
                return int(table[y])

            q = fourier_power_spectrum(n, f)
            all_overlaps = shift_bhattacharyya_overlaps(q)[1:]
            max_overlaps.append(float(np.max(all_overlaps)))
            fixed_shift_overlaps.append(float(all_overlaps[0]))
            average_shift_overlaps.append(float(np.mean(all_overlaps)))
            x = int(rng.integers(d))
            max_t = max(success_by_t)
            outcomes = sample_hadamard_outcomes(n, x, f, max_t, rng)

            for t in success_by_t:
                estimate = ml_decode_hadamard_outcomes(n, outcomes[:t], f)
                success_by_t[t] += int(estimate == x)

        results.append(
            {
                "n": n,
                "dimension": d,
                "trials": trials,
                "mean_beta_max": float(np.mean(max_overlaps)),
                "median_beta_max": float(np.median(max_overlaps)),
                "q95_beta_max": float(np.quantile(max_overlaps, 0.95)),
                "mean_fixed_shift_beta": float(np.mean(fixed_shift_overlaps)),
                "sd_fixed_shift_beta": (
                    float(np.std(fixed_shift_overlaps, ddof=1)) if trials > 1 else 0.0
                ),
                "mean_average_shift_beta": float(np.mean(average_shift_overlaps)),
                "ml_success": {
                    str(t): success_by_t[t] / trials for t in success_by_t
                },
            }
        )

    return {
        "experiment": "hadamard_sampling_ml",
        "seed": seed,
        "function_ensemble": "uniform random Boolean truth table",
        "splitter_measurement": "Hadamard basis, independently on each copy",
        "recipient_decoder": "full-spectrum maximum likelihood after f disclosure",
        "multipliers": multipliers,
        "results": results,
        "warning": "Finite-size evidence only; decoder uses exponential classical computation.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", nargs="+", type=int, default=[4, 5, 6, 7, 8])
    parser.add_argument("--trials", type=int, default=200)
    parser.add_argument("--multipliers", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument("--seed", type=int, default=20261219)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    if (
        args.trials <= 0
        or any(n < 1 for n in args.n)
        or any(m <= 0 for m in args.multipliers)
    ):
        parser.error("n, trials, and multipliers must be positive")

    result = run_experiment(args.n, args.trials, args.multipliers, args.seed)
    serialized = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized + "\n", encoding="utf-8")
    print(serialized)


if __name__ == "__main__":
    main()
