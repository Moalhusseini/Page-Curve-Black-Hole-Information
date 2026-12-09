# Page Curve Simulator: A Toy Model of the Black Hole Information Paradox

A small, reproducible Python project exploring the **Page curve** using random pure quantum states.

## Research question

How can the entanglement entropy of a radiation subsystem evolve when the total radiation–black-hole system is modeled as a globally pure quantum state?

## Scientific idea

For a bipartite pure state of radiation \(R\) and remaining black hole \(B\),

\[
S(R)=-\mathrm{Tr}(\rho_R\log_2\rho_R),\qquad
\rho_R=\mathrm{Tr}_B(|\psi\rangle\langle\psi|).
\]

The Page-curve behavior is that the radiation entropy can initially rise as radiation becomes entangled with the remaining system, reach a maximum near the balanced partition, and then fall as the remaining subsystem becomes smaller. The total state remains pure throughout this toy model.

This illustrates an important information-theoretic aspect of the black-hole information problem. **It does not solve the black-hole information paradox.**

## Model and assumptions

- The total system contains `N` qubits.
- A normalized random complex state is sampled from the unitarily invariant (Haar) ensemble.
- The first `k` qubits are designated as radiation \(R\); the other `N-k` qubits represent the remaining black hole \(B\).
- The von Neumann entropy \(S(R)\) is calculated for each bipartition and averaged over repeated random states.

The random-state ensemble is a standard toy model for generic highly entangled states. It is **not** a dynamical model of gravitational collapse, Hawking pair creation, spacetime geometry, or a real evaporating black hole.

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS / Linux:
```bash
source .venv/bin/activate
```

Install dependencies and run:

```bash
pip install -r requirements.txt
python src/page_curve.py --qubits 8 --samples 100
```

Outputs:
- `results/page_curve.png`
- `results/page_curve.csv`

Run tests:

```bash
python -m unittest discover -s tests
```

## Repository structure

```text
page-curve-black-hole-information/
├── README.md
├── requirements.txt
├── src/
│   └── page_curve.py
├── tests/
│   └── test_page_curve.py
└── results/
```

## Interpretation

- At `k = 0`, the radiation subsystem is empty, so its entropy is zero.
- Near an equal split, a generic random pure state is typically highly entangled and the radiation entropy is large.
- At `k = N`, the radiation contains the entire pure system, so its entropy returns to zero.

The final decrease is a consequence of the global-purity assumption in this model. It is not a derivation that real black-hole radiation must follow this curve.

## Limitations and next steps

1. Increase the number of qubits and random samples to study finite-size effects.
2. Compare Monte Carlo results with the Page theorem's expected entropy.
3. Introduce a simple sequential unitary evaporation model.
4. Later, connect the model to Hawking-pair entanglement and information recovery.

## References

- Page, D. N. (1993). *Information in black hole radiation*. Physical Review Letters, 71, 3743–3746. https://doi.org/10.1103/PhysRevLett.71.3743
- Page, D. N. (1993). *Average entropy of a subsystem*. Physical Review Letters, 71, 1291–1294. https://doi.org/10.1103/PhysRevLett.71.1291

## Compare different system sizes

To compare systems containing 6, 8, 10, and 12 qubits, run:

```bash
python src/compare_system_sizes.py --sizes 6 8 10 12 --samples 100 --seed 42
```

This creates:
- `results/page_curve_sizes.csv`
- `results/page_curve_sizes.png`

The comparison plot uses the radiation fraction `k/N` on the horizontal axis and normalized entropy `S(R)/N` on the vertical axis. Normalization makes systems of different sizes easier to compare. Error bars show the standard deviation across random-state samples, divided by `N`.

This remains a random-pure-state toy model, not a dynamical black-hole evaporation simulation.
