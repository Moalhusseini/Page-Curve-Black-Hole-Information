import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from page_curve import random_pure_state, subsystem_entropy, simulate_page_curve


class TestPageCurve(unittest.TestCase):
    def test_random_state_is_normalized(self):
        psi = random_pure_state(16, np.random.default_rng(1))
        self.assertAlmostEqual(np.linalg.norm(psi), 1.0, places=12)

    def test_empty_and_full_subsystems_have_zero_entropy(self):
        psi = random_pure_state(16, np.random.default_rng(2))
        self.assertAlmostEqual(subsystem_entropy(psi, 4, 0), 0.0)
        self.assertAlmostEqual(subsystem_entropy(psi, 4, 4), 0.0)

    def test_bell_pair_has_one_bit_entropy(self):
        psi = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
        self.assertAlmostEqual(subsystem_entropy(psi, 2, 1), 1.0, places=10)

    def test_simulation_is_reproducible(self):
        a = simulate_page_curve(4, 5, seed=7)
        b = simulate_page_curve(4, 5, seed=7)
        np.testing.assert_allclose(a[1], b[1])
        np.testing.assert_allclose(a[2], b[2])


if __name__ == "__main__":
    unittest.main()
