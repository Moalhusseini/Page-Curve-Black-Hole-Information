"""Monte Carlo Page-curve toy model using Haar-random pure states."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def random_pure_state(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Sample a normalized complex Gaussian vector (Haar-distributed direction)."""
    psi = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    return psi / np.linalg.norm(psi)


def subsystem_entropy(psi: np.ndarray, n_total: int, n_radiation: int) -> float:
    """Return S(R) in bits for a pure N-qubit state, with first k qubits as R."""
    if not 0 <= n_radiation <= n_total:
        raise ValueError("n_radiation must be between 0 and n_total.")
    if psi.size != 2**n_total:
        raise ValueError("State-vector dimension must equal 2**n_total.")
    if n_radiation == 0 or n_radiation == n_total:
        # The full state is pure; the empty subsystem has zero entropy.
        return 0.0

    dim_r = 2**n_radiation
    dim_b = 2**(n_total - n_radiation)
    matrix = psi.reshape(dim_r, dim_b)

    # For a globally pure bipartite state, S(R) = S(B).
    # Diagonalize the smaller reduced density matrix to reduce computation.
    if dim_r <= dim_b:
        rho_small = matrix @ matrix.conj().T
    else:
        rho_small = matrix.T @ matrix.conj()
    eigenvalues = np.linalg.eigvalsh(rho_small).real
    eigenvalues = np.clip(eigenvalues, 0.0, None)
    nonzero = eigenvalues[eigenvalues > 1e-14]
    return float(-np.sum(nonzero * np.log2(nonzero)))


def simulate_page_curve(
    n_total: int = 8, samples: int = 100, seed: int = 42
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return radiation-qubit counts, mean entropies, and standard deviations."""
    if n_total < 2:
        raise ValueError("Use at least 2 qubits.")
    if samples < 1:
        raise ValueError("samples must be positive.")

    rng = np.random.default_rng(seed)
    k_values = np.arange(n_total + 1)
    entropy_samples = np.zeros((samples, n_total + 1))

    for sample in range(samples):
        psi = random_pure_state(2**n_total, rng)
        for k in k_values:
            entropy_samples[sample, k] = subsystem_entropy(psi, n_total, int(k))

    return k_values, entropy_samples.mean(axis=0), entropy_samples.std(axis=0)


def save_outputs(
    k: np.ndarray, mean: np.ndarray, std: np.ndarray, n_total: int, samples: int
) -> None:
    results_dir = Path(__file__).resolve().parents[1] / "results"
    results_dir.mkdir(exist_ok=True)

    csv_path = results_dir / "page_curve.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["radiation_qubits", "mean_entropy_bits", "std_entropy_bits"])
        writer.writerows(zip(k, mean, std))

    plt.figure(figsize=(8, 5))
    plt.errorbar(k, mean, yerr=std, marker="o", capsize=3,
                 label=f"Random pure states (mean ± SD, {samples} samples)")
    plt.plot(k, k, "--", label="Monotonic Hawking-like trend (schematic only)")
    plt.xlabel("Number of radiation qubits, k")
    plt.ylabel("Radiation von Neumann entropy, S(R) [bits]")
    plt.title(f"Page-curve toy model ({n_total} total qubits)")
    plt.xticks(k)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(results_dir / "page_curve.png", dpi=180)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qubits", type=int, default=8, help="Total number of qubits (default: 8)")
    parser.add_argument("--samples", type=int, default=100, help="Random states (default: 100)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    args = parser.parse_args()

    k, mean, std = simulate_page_curve(args.qubits, args.samples, args.seed)
    save_outputs(k, mean, std, args.qubits, args.samples)
    print("Radiation qubits | Mean entropy (bits) | SD")
    for ki, mi, si in zip(k, mean, std):
        print(f"{ki:16d} | {mi:19.6f} | {si:.6f}")
    print("\nSaved results/page_curve.csv and results/page_curve.png")


if __name__ == "__main__":
    main()
