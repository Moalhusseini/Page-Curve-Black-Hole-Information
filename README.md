# Page Curve and Black Hole Information

A computational exploration of the Page curve using random pure quantum states and bipartite entanglement entropy.

This project investigates how the von Neumann entropy of a subsystem changes as the subsystem size increases. It uses numerical simulations of Haar-random pure quantum states to reproduce key qualitative features associated with the Page curve.

---

## 1. Research Objective

The central objective of this project is to study the behavior of entanglement entropy in bipartite quantum systems and examine how the entropy of one subsystem evolves as the partition between two subsystems changes.
# Page Curve and Black Hole Information

A computational exploration of the Page curve using random pure quantum states and bipartite entanglement entropy.

This project investigates how the von Neumann entropy of a subsystem changes as the subsystem size increases. It uses numerical simulations of Haar-random pure quantum states to reproduce key qualitative features associated with the Page curve.

---

## 1. Research Objective

The central objective of this project is to study the behavior of entanglement entropy in bipartite quantum systems and examine how the entropy of one subsystem evolves as the partition between two subsystems changes.

The project addresses two main questions:

1. How does the entanglement entropy change as the radiation subsystem grows?
2. How does the normalized entropy profile behave across systems with different total numbers of qubits?

To investigate these questions, the project implements two numerical experiments based on random pure quantum states.

---

## 2. Scientific Background

### 2.1 The Page Curve

The Page curve is associated with the evolution of entanglement entropy during black hole evaporation.

In the simplified bipartite picture, a quantum system is divided into two subsystems:

- **R:** Radiation subsystem.
- **B:** Remaining subsystem.

For a globally pure quantum state, the entanglement entropies of the two complementary subsystems are equal:

$$
S(R)=S(B)
$$

The von Neumann entropy is defined as:

$$
S(\rho_R)=-\mathrm{Tr}\left(\rho_R\log_2\rho_R\right)
$$

where:

- $\rho_R$ is the reduced density matrix of subsystem R.
- $\mathrm{Tr}$ denotes the matrix trace.
- The logarithm is taken in base 2, so entropy is measured in bits.

The reduced density matrix is obtained by taking the partial trace over subsystem B:

$$
\rho_R=\mathrm{Tr}_B\left(|\psi\rangle\langle\psi|\right)
$$

where $|\psi\rangle$ is the global pure state.

### 2.2 Expected Entropy Behavior

For a globally pure bipartite system:

- When R is empty, its entropy is zero.
- As R grows, its entanglement entropy generally increases.
- The entropy reaches its maximum near a balanced partition.
- As R becomes the entire system, its entropy returns to zero because the global state is pure.

This behavior provides the qualitative structure investigated in the numerical experiments.

---

## 3. Computational Methodology

The project uses random pure quantum states generated from normalized complex Gaussian vectors.

The procedure is:

1. Generate a complex random vector.
2. Normalize the vector to unit length.
3. Interpret the normalized vector as a pure quantum state.
4. Construct the density matrix.
5. Divide the system into subsystems R and B.
6. Calculate the reduced density matrix using the partial trace.
7. Calculate the von Neumann entropy.
8. Repeat the procedure across multiple random samples.
9. Calculate the mean entropy and standard deviation.

The normalized complex Gaussian construction produces random state vectors distributed according to the Haar measure on the complex unit sphere.

The numerical results are therefore statistical estimates based on random pure quantum states.

---

## 4. Numerical Experiments

### Experiment 1: Page Curve for a Fixed System Size

**Source file:** `src/page_curve.py`

The first experiment investigates the entanglement entropy of a system with a fixed total number of qubits.

The default configuration uses:

- Total system size: 8 qubits.
- Random samples: 100.
- Random seed: 42.

For each possible subsystem size, the simulation calculates the mean entropy and standard deviation across the generated random states.

Run the experiment:

```bash
python src/page_curve.py --qubits 8 --samples 100
```

Optional parameters:

```bash
python src/page_curve.py --qubits 8 --samples 100 --seed 42
```

**Generated outputs:**

- `results/page_curve.csv`
- `results/page_curve.png`

The plot shows the mean entanglement entropy as a function of the radiation subsystem size.

The orange dashed curve in the plot is a schematic Hawking-like trend for visual comparison. It is not generated from the numerical simulation and should not be interpreted as an additional simulation result.

### Experiment 2: Comparison Across Different System Sizes

**Source file:** `src/compare_system_sizes.py`

The second experiment extends the analysis by comparing systems with different total numbers of qubits.

The default system sizes are:

- 6 qubits.
- 8 qubits.
- 10 qubits.
- 12 qubits.

For each system size, the simulation calculates the mean entanglement entropy across random samples.

To compare systems of different sizes, the entropy is normalized by the total number of qubits:

$$
S_{\mathrm{normalized}}=\frac{S(R)}{N}
$$

The radiation subsystem size is also expressed as a fraction of the total system size:

$$
f_R=\frac{k}{N}
$$

where:

- $k$ is the number of radiation qubits.
- $N$ is the total number of qubits.

This allows the entropy profiles of different system sizes to be compared on a common normalized scale.

Run the experiment:

```bash
python src/compare_system_sizes.py --sizes 6 8 10 12 --samples 100 --seed 42
```

**Generated outputs:**

- `results/page_curve_sizes.csv`
- `results/page_curve_sizes.png`

The comparison plot displays the normalized mean entropy for each system size. The standard deviation is also normalized by the total number of qubits.

---

## 5. Reproducibility and Random Seeds

Random seeds are used to make the numerical experiments reproducible.

Both experiments accept a `--seed` parameter, with a default value of 42.

In the first experiment, the specified seed is used directly for the random-state generation.

In the second experiment, the implementation uses:

```python
seed + n_total
```

for each system size, where `n_total` represents the total number of qubits in that system.

Consequently, when the base seed is 42, the effective seeds are:

| Total qubits | Effective seed |
|---:|---:|
| 6 | 48 |
| 8 | 50 |
| 10 | 52 |
| 12 | 54 |

**Important methodological note:**

The second experiment uses a different random seed for each system size. This makes each system-size simulation reproducible when the same base seed and configuration are used.

However, the random samples generated for different system sizes are not based on a shared seed. Therefore, the comparison is not a paired comparison using common random samples across system sizes.

This distinction is important when interpreting statistical differences between the resulting entropy curves.

For exact reproducibility, retain the following:

- The base random seed.
- The system sizes.
- The number of random samples.
- The source-code version.
- The Python and dependency versions.

---

## 6. Example Numerical Results

An example execution of the second experiment used:

```bash
python src/compare_system_sizes.py --sizes 6 8 10 12 --samples 100 --seed 42
```

The resulting peak mean entropies were:

| System size | Peak mean entropy (bits) | Peak at radiation qubits |
|---:|---:|---:|
| 6 | 2.294913 | 3 |
| 8 | 3.283154 | 4 |
| 10 | 4.274462 | 5 |
| 12 | 5.278860 | 6 |

These values are outputs from one execution of the numerical experiment with the specified configuration.

They illustrate that the peak mean entropy increases with the total system size and occurs near an equally divided bipartition.

These results should be interpreted within the assumptions of the random-state model, rather than as direct measurements of physical black hole evaporation.

---

## 7. Project Structure

```text
page-curve-black-hole-information/
│
├── src/
│   ├── page_curve.py
│   └── compare_system_sizes.py
│
├── tests/
│   ├── test_page_curve.py
│   └── test_compare_system_sizes.py
│
├── results/
│   ├── page_curve.csv
│   ├── page_curve.png
│   ├── page_curve_sizes.csv
│   ├── page_curve_sizes.png
│   └── test_results.txt
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 8. Installation and Requirements

### Requirements

- Python 3.10 or later.
- NumPy.
- Matplotlib.

The required Python packages are listed in `requirements.txt`.

### Installation

Clone the repository:

```bash
git clone https://github.com/Moalhusseini/Page-Curve-Black-Hole-Information.git
```

Navigate to the project directory:

```bash
cd Page-Curve-Black-Hole-Information
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 9. Testing and Validation

The project includes automated unit tests for both numerical experiments.

The tests cover:

- Random-state normalization.
- Entropy calculation for a Bell pair.
- Zero entropy for empty and full subsystems.
- Non-negative and finite entropy values.
- Correct output dimensions.
- Reproducibility with fixed random seeds.
- Correct handling of multiple system sizes.

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

**Current validation status:**

The implemented test suite contains nine tests, and all nine passed in the recorded execution.

```text
Ran 9 tests
OK
```

The test results are also documented in:

```text
results/test_results.txt
```

---

## 10. Scientific Scope and Limitations

This project is a simplified numerical investigation of entanglement entropy in random bipartite quantum systems.

It is important to distinguish the computational model from a complete physical description of black hole evaporation.

The current implementation:

- Uses Haar-random pure quantum states.
- Studies bipartite entanglement entropy.
- Does not dynamically simulate black hole evaporation.
- Does not model spacetime geometry or gravitational dynamics.
- Does not implement a microscopic theory of quantum gravity.
- Does not demonstrate physical information recovery from an evaporating black hole.

Therefore, the results reproduce qualitative features associated with Page-curve behavior in a simplified quantum-information setting.

They should not be interpreted as a direct physical simulation or proof of the resolution of the black hole information paradox.

---

## 11. References

1. Page, D. N. (1993). *Information in black hole radiation*. Physical Review Letters, 71(23), 3743–3746.

   https://doi.org/10.1103/PhysRevLett.71.3743

2. Page, D. N. (1993). *Average entropy of a subsystem*. Physical Review Letters, 71(9), 1291–1294.

   https://doi.org/10.1103/PhysRevLett.71.1291

---

## 12. Future Work

Potential extensions include:

- Increasing the number of random samples to improve statistical estimates.
- Investigating larger quantum systems.
- Comparing numerical results with analytical Page-curve predictions.
- Studying finite-size effects.
- Investigating alternative random-state ensembles.
- Exploring more physically motivated models of black hole evaporation.

---

## Author

**Mohammed Alhusseini**

GitHub: [Moalhusseini](https://github.com/Moalhusseini)

---

*This repository is an educational and computational research project exploring the relationship between quantum entanglement, information theory, and the Page curve.*
The project addresses two main questions:

1. How does the entanglement entropy change as the radiation subsystem grows?
2. How does the normalized entropy profile behave across systems with different total numbers of qubits?

To investigate these questions, the project implements two numerical experiments based on random pure quantum states.

---

## 2. Scientific Background

### 2.1 The Page Curve

The Page curve is associated with the evolution of entanglement entropy during black hole evaporation.

In the simplified bipartite picture, a quantum system is divided into two subsystems:

- **R:** Radiation subsystem.
- **B:** Remaining subsystem.

For a globally pure quantum state, the entanglement entropies of the two complementary subsystems are equal:

$$
S(R)=S(B)
$$
The von Neumann entropy is defined as:

$$
S(\rho_R)=-\operatorname{Tr}(\rho_R\log_2\rho_R)
$$

where:

-$ rho_R$ is the reduced density matrix of subsystem R.
- $operatorname{Tr}$ denotes the matrix trace.
- The logarithm is taken in base 2, so entropy is measured in bits.

The reduced density matrix is obtained by taking the partial trace over subsystem B:

$$
\rho_R=\operatorname{Tr}_B(|\psi\rangle\langle\psi|)
$$

where $psi\rangle$ is the global pure state.

### 2.2 Expected Entropy Behavior

For a globally pure bipartite system:

- When R is empty, its entropy is zero.
- As R grows, its entanglement entropy generally increases.
- The entropy reaches its maximum near a balanced partition.
- As R becomes the entire system, its entropy returns to zero because the global state is pure.

This behavior provides the qualitative structure investigated in the numerical experiments.

---

## 3. Computational Methodology

The project uses random pure quantum states generated from normalized complex Gaussian vectors.

The procedure is:

1. Generate a complex random vector.
2. Normalize the vector to unit length.
3. Interpret the normalized vector as a pure quantum state.
4. Construct the density matrix.
5. Divide the system into subsystems R and B.
6. Calculate the reduced density matrix using the partial trace.
7. Calculate the von Neumann entropy.
8. Repeat the procedure across multiple random samples.
9. Calculate the mean entropy and standard deviation.

The normalized complex Gaussian construction produces random state vectors distributed according to the Haar measure on the complex unit sphere.

The numerical results are therefore statistical estimates based on random pure quantum states.

---

## 4. Numerical Experiments

### Experiment 1: Page Curve for a Fixed System Size

**Source file:** `src/page_curve.py`

The first experiment investigates the entanglement entropy of a system with a fixed total number of qubits.

The default configuration uses:

- Total system size: 8 qubits.
- Random samples: 100.
- Random seed: 42.

For each possible subsystem size, the simulation calculates the mean entropy and standard deviation across the generated random states.

Run the experiment:

```bash
python src/page_curve.py --qubits 8 --samples 100
```

Optional parameters:

```bash
python src/page_curve.py --qubits 8 --samples 100 --seed 42
```

**Generated outputs:**

- `results/page_curve.csv`
- `results/page_curve.png`

The plot shows the mean entanglement entropy as a function of the radiation subsystem size.

The orange dashed curve in the plot is a schematic Hawking-like trend for visual comparison. It is not generated from the numerical simulation and should not be interpreted as an additional simulation result.

### Experiment 2: Comparison Across Different System Sizes

**Source file:** `src/compare_system_sizes.py`

The second experiment extends the analysis by comparing systems with different total numbers of qubits.

The default system sizes are:

- 6 qubits.
- 8 qubits.
- 10 qubits.
- 12 qubits.

For each system size, the simulation calculates the mean entanglement entropy across random samples.

To compare systems of different sizes, the entropy is normalized by the total number of qubits:

\[
S_{\text{normalized}}=\frac{S(R)}{N}
\]

The radiation subsystem size is also expressed as a fraction of the total system size:

\[
f_R=\frac{k}{N}
\]

where:

- \(k\) is the number of radiation qubits.
- \(N\) is the total number of qubits.

This allows the entropy profiles of different system sizes to be compared on a common normalized scale.

Run the experiment:

```bash
python src/compare_system_sizes.py --sizes 6 8 10 12 --samples 100 --seed 42
```

**Generated outputs:**

- `results/page_curve_sizes.csv`
- `results/page_curve_sizes.png`

The comparison plot displays the normalized mean entropy for each system size. The standard deviation is also normalized by the total number of qubits.

---

## 5. Reproducibility and Random Seeds

Random seeds are used to make the numerical experiments reproducible.

Both experiments accept a `--seed` parameter, with a default value of 42.

In the first experiment, the specified seed is used directly for the random-state generation.

In the second experiment, the implementation uses:

```python
seed + n_total
```

for each system size, where `n_total` represents the total number of qubits in that system.

Consequently, when the base seed is 42, the effective seeds are:

| Total qubits | Effective seed |
|---:|---:|
| 6 | 48 |
| 8 | 50 |
| 10 | 52 |
| 12 | 54 |

**Important methodological note:**

The second experiment uses a different random seed for each system size. This makes each system-size simulation reproducible when the same base seed and configuration are used.

However, the random samples generated for different system sizes are not based on a shared seed. Therefore, the comparison is not a paired comparison using common random samples across system sizes.

This distinction is important when interpreting statistical differences between the resulting entropy curves.

For exact reproducibility, retain the following:

- The base random seed.
- The system sizes.
- The number of random samples.
- The source-code version.
- The Python and dependency versions.

---

## 6. Example Numerical Results

An example execution of the second experiment used:

```bash
python src/compare_system_sizes.py --sizes 6 8 10 12 --samples 100 --seed 42
```

The resulting peak mean entropies were:

| System size | Peak mean entropy (bits) | Peak at radiation qubits |
|---:|---:|---:|
| 6 | 2.294913 | 3 |
| 8 | 3.283154 | 4 |
| 10 | 4.274462 | 5 |
| 12 | 5.278860 | 6 |

These values are outputs from one execution of the numerical experiment with the specified configuration.

They illustrate that the peak mean entropy increases with the total system size and occurs near an equally divided bipartition.

These results should be interpreted within the assumptions of the random-state model, rather than as direct measurements of physical black hole evaporation.

---

## 7. Project Structure

```text
page-curve-black-hole-information/
│
├── src/
│   ├── page_curve.py
│   └── compare_system_sizes.py
│
├── tests/
│   ├── test_page_curve.py
│   └── test_compare_system_sizes.py
│
├── results/
│   ├── page_curve.csv
│   ├── page_curve.png
│   ├── page_curve_sizes.csv
│   ├── page_curve_sizes.png
│   └── test_results.txt
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 8. Installation and Requirements

### Requirements

- Python 3.10 or later.
- NumPy.
- Matplotlib.

The required Python packages are listed in `requirements.txt`.

### Installation

Clone the repository:

```bash
git clone https://github.com/Moalhusseini/Page-Curve-Black-Hole-Information.git
```

Navigate to the project directory:

```bash
cd Page-Curve-Black-Hole-Information
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 9. Testing and Validation

The project includes automated unit tests for both numerical experiments.

The tests cover:

- Random-state normalization.
- Entropy calculation for a Bell pair.
- Zero entropy for empty and full subsystems.
- Non-negative and finite entropy values.
- Correct output dimensions.
- Reproducibility with fixed random seeds.
- Correct handling of multiple system sizes.

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

**Current validation status:**

The implemented test suite contains nine tests, and all nine passed in the recorded execution.

```text
Ran 9 tests
OK
```

The test results are also documented in:

```text
results/test_results.txt
```

---

## 10. Scientific Scope and Limitations

This project is a simplified numerical investigation of entanglement entropy in random bipartite quantum systems.

It is important to distinguish the computational model from a complete physical description of black hole evaporation.

The current implementation:

- Uses Haar-random pure quantum states.
- Studies bipartite entanglement entropy.
- Does not dynamically simulate black hole evaporation.
- Does not model spacetime geometry or gravitational dynamics.
- Does not implement a microscopic theory of quantum gravity.
- Does not demonstrate physical information recovery from an evaporating black hole.

Therefore, the results reproduce qualitative features associated with Page-curve behavior in a simplified quantum-information setting.

They should not be interpreted as a direct physical simulation or proof of the resolution of the black hole information paradox.

---

## 11. References

1. Page, D. N. (1993). *Information in black hole radiation*. Physical Review Letters, 71(23), 3743–3746.

   https://doi.org/10.1103/PhysRevLett.71.3743

2. Page, D. N. (1993). *Average entropy of a subsystem*. Physical Review Letters, 71(9), 1291–1294.

   https://doi.org/10.1103/PhysRevLett.71.1291

---

## 12. Future Work

Potential extensions include:

- Increasing the number of random samples to improve statistical estimates.
- Investigating larger quantum systems.
- Comparing numerical results with analytical Page-curve predictions.
- Studying finite-size effects.
- Investigating alternative random-state ensembles.
- Exploring more physically motivated models of black hole evaporation.

---

## Author

**Mohammed Alhusseini**

GitHub: [Moalhusseini](https://github.com/Moalhusseini)

---

*This repository is an educational and computational research project exploring the relationship between quantum entanglement, information theory, and the Page curve.*
