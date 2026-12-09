import sys
import unittest
from pathlib import Path

import numpy as np

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from compare_system_sizes import run_comparison


class TestSystemSizeComparison(unittest.TestCase):

    def test_all_requested_system_sizes_are_returned(self):
        sizes = [6, 8, 10, 12]
        results = run_comparison(sizes=sizes, samples=10, seed=42)
        self.assertEqual(set(results.keys()), set(sizes))

    def test_entropy_arrays_have_correct_length(self):
        sizes = [6, 8, 10, 12]
        results = run_comparison(sizes=sizes, samples=10, seed=42)
        for n in sizes:
            k, mean, std = results[n]
            self.assertEqual(len(k), n + 1)
            self.assertEqual(len(mean), n + 1)
            self.assertEqual(len(std), n + 1)

    def test_entropy_values_are_finite_and_nonnegative(self):
        results = run_comparison(sizes=[6, 8], samples=10, seed=42)
        for k, mean, std in results.values():
            self.assertTrue(np.all(np.isfinite(mean)))
            self.assertTrue(np.all(np.isfinite(std)))
            self.assertTrue(np.all(mean >= -1e-10))
            self.assertTrue(np.all(std >= 0))

    def test_entropy_at_empty_and_full_subsystems_is_zero(self):
        results = run_comparison(sizes=[6, 8], samples=10, seed=42)
        for k, mean, std in results.values():
            self.assertAlmostEqual(mean[0], 0.0, places=10)
            self.assertAlmostEqual(mean[-1], 0.0, places=10)

    def test_simulation_is_reproducible(self):
        first = run_comparison(sizes=[6, 8], samples=10, seed=42)
        second = run_comparison(sizes=[6, 8], samples=10, seed=42)
        for n in [6, 8]:
            for a, b in zip(first[n], second[n]):
                np.testing.assert_allclose(a, b)


if __name__ == "__main__":
    unittest.main()
