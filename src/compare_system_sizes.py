"""Compare normalized Page curves for several total system sizes."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from page_curve import simulate_page_curve


def run_comparison(sizes: list[int], samples: int, seed: int):
    """Simulate each size and return results keyed by total qubit count."""
    results = {}
    for n_total in sizes:
        k, mean, std = simulate_page_curve(
            n_total=n_total, samples=samples, seed=seed + n_total
        )
        results[n_total] = (k, mean, std)
    return results


def save_comparison(results, samples: int) -> None:
    results_dir = Path(__file__).resolve().parents[1] / "results"
    results_dir.mkdir(exist_ok=True)

    csv_path = results_dir / "page_curve_sizes.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "total_qubits", "radiation_qubits", "radiation_fraction",
            "mean_entropy_bits", "normalized_entropy", "std_entropy_bits",
        ])
        for n_total, (k, mean, std) in results.items():
            for ki, mi, si in zip(k, mean, std):
                writer.writerow([
                    n_total, int(ki), ki / n_total, mi, mi / n_total, si
                ])

    plt.figure(figsize=(9, 6))
    for n_total, (k, mean, std) in results.items():
        fraction = k / n_total
        plt.errorbar(
            fraction, mean / n_total, yerr=std / n_total,
            marker="o", capsize=2, linewidth=1.5,
            label=f"N = {n_total} qubits",
        )
    plt.xlabel("Radiation fraction, k / N")
    plt.ylabel("Normalized radiation entropy, S(R) / N [bits per qubit]")
    plt.title(f"Page-curve comparison across system sizes ({samples} samples each)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(results_dir / "page_curve_sizes.png", dpi=200)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sizes", type=int, nargs="+", default=[6, 8, 10, 12],
        help="Total qubit counts (default: 6 8 10 12)",
    )
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if any(n < 2 for n in args.sizes):
        parser.error("Every system size must be at least 2 qubits.")
    if args.samples < 1:
        parser.error("--samples must be positive.")

    results = run_comparison(args.sizes, args.samples, args.seed)
    save_comparison(results, args.samples)

    print("System size | Peak mean entropy (bits) | Peak at radiation qubits")
    for n_total, (k, mean, _std) in results.items():
        peak_index = int(np.argmax(mean))
        print(f"{n_total:11d} | {mean[peak_index]:24.6f} | {int(k[peak_index]):25d}")
    print("\nSaved results/page_curve_sizes.csv and results/page_curve_sizes.png")


if __name__ == "__main__":
    main()
