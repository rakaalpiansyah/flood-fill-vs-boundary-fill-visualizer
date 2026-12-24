import unittest

import numpy as np

from main import AnimatedFilling


class FillTests(unittest.TestCase):
    def generators(self, grid, row, col, step=1):
        yield AnimatedFilling.flood_fill_generator(grid, row, col, 2, 0, step)
        yield AnimatedFilling.boundary_fill_generator(grid, row, col, 2, 1, step)

    def test_outside_seed_returns_one_unchanged_frame(self):
        grid = np.zeros((2, 3), dtype=int)
        for seed in [(-1, 0), (0, -1), (2, 0), (0, 3)]:
            for frames in self.generators(grid, *seed):
                with self.subTest(seed=seed, method=frames.__name__):
                    frame, = frames
                    np.testing.assert_array_equal(frame, grid)
                    self.assertFalse(np.shares_memory(frame, grid))

    def test_nonpositive_step_is_invalid(self):
        for step in [0, -1]:
            for frames in self.generators(np.zeros((1, 1)), 0, 0, step):
                with self.subTest(step=step, method=frames.__name__):
                    with self.assertRaisesRegex(ValueError, 'yield_step'):
                        next(frames)

    def test_edge_seed_respects_barrier_and_keeps_input(self):
        grid = np.array([[0, 1, 0], [0, 1, 0]])
        for frames in self.generators(grid, 1, 2):
            np.testing.assert_array_equal(list(frames)[-1], [[0, 1, 2], [0, 1, 2]])
            np.testing.assert_array_equal(grid, [[0, 1, 0], [0, 1, 0]])
