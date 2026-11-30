"""Tests for finding and removing one vertical seam.

Run with: python -m unittest discover -s Tests -p 'test.py'
"""

import unittest

from src.main import (calculate_energy, carve_one_seam, find_seam,
                      find_seam_recursive, remove_seam)


class SeamTests(unittest.TestCase):
    def test_small_and_single_row(self):
        self.assertEqual(find_seam([[7]]), ([0], 7))
        self.assertEqual(find_seam([[5, 2, 3, 2, 8]]), ([1], 2))

    def test_single_column(self):
        self.assertEqual(find_seam([[1], [2], [3], [4], [5]]),
                         ([0, 0, 0, 0, 0], 15))

    def test_uniform_energy_and_ties(self):
        energy = [[1, 1, 1] for _ in range(3)]
        self.assertEqual(find_seam(energy), ([0, 0, 0], 3))
        self.assertEqual(find_seam_recursive(energy), find_seam(energy))

    def test_diagonal_and_boundaries(self):
        cases = [
            ([[0, 9, 9, 9], [9, 0, 9, 9], [9, 9, 0, 9], [9, 9, 9, 0]],
             [0, 1, 2, 3]),
            ([[0, 9, 9], [0, 9, 9], [0, 9, 9]], [0, 0, 0]),
            ([[9, 9, 0], [9, 9, 0], [9, 9, 0]], [2, 2, 2]),
        ]
        for energy, expected in cases:
            with self.subTest(energy=energy):
                self.assertEqual(find_seam(energy), (expected, 0))
                self.assertEqual(find_seam_recursive(energy), (expected, 0))

    def test_competing_paths_against_baseline(self):
        energy = [[2, 1, 2], [1, 4, 1], [2, 1, 2], [1, 4, 1]]
        seam, cost = find_seam(energy)
        self.assertEqual((seam, cost), find_seam_recursive(energy))
        self.assertEqual(cost, 4)
        self.assertTrue(all(abs(a - b) <= 1 for a, b in zip(seam, seam[1:])))

    def test_energy_for_grayscale_and_rgb(self):
        self.assertEqual(calculate_energy([[0, 10], [20, 30]]),
                         [[30, 30], [30, 30]])
        self.assertEqual(calculate_energy([[(0, 0, 0), (1, 2, 3)]]),
                         [[6, 6]])

    def test_removal_and_complete_workflow(self):
        image = [[0, 10], [20, 30]]
        self.assertEqual(carve_one_seam(image), ([[10], [30]], [0, 0], 60))
        self.assertEqual(image, [[0, 10], [20, 30]])
        self.assertEqual(remove_seam([[1, 2, 3], [4, 5, 6]], [1, 2]),
                         [[1, 3], [4, 5]])

    def test_invalid_inputs(self):
        for energy in ([], [[]], [[1], [1, 2]]):
            with self.subTest(energy=energy), self.assertRaises(ValueError):
                find_seam(energy)
        for seam in ([0], [0, 2], [0, 3]):
            with self.subTest(seam=seam), self.assertRaises(ValueError):
                remove_seam([[1, 2, 3], [4, 5, 6]], seam)
        with self.assertRaises(ValueError):
            remove_seam([[1]], [0])


if __name__ == '__main__':
    unittest.main()
