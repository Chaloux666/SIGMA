import unittest
import numpy as np
from src.fractal_generator import generate_fractal


class GeneratorTests(unittest.TestCase):
    def test_zero(self): self.assertEqual(generate_fractal(0), ([0], [0]))
    def test_seed(self): self.assertEqual(generate_fractal(100, seed=42), generate_fractal(100, seed=42))
    def test_length_and_step(self):
        x, y = generate_fractal(100, seed=42)
        self.assertEqual((len(x), len(y)), (101, 101))
        np.testing.assert_allclose(np.hypot(np.diff(x), np.diff(y)), 1, atol=1e-12)
    def test_negative(self):
        with self.assertRaises(ValueError): generate_fractal(-1)
    def test_limit(self):
        with self.assertRaises(ValueError): generate_fractal(1_000_001)
    def test_type(self):
        for n in [True, 2.5, '3']:
            with self.subTest(n=n), self.assertRaises(TypeError): generate_fractal(n)


if __name__ == '__main__': unittest.main()
