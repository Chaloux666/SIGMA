import unittest
import numpy as np
from src.fractal_generator import generate_fractal, generate_fractal_fast

class FastTests(unittest.TestCase):
    def test_reference_equivalence(self):
        for seed in (0, 1, 42, 2026):
            for n in (0, 1, 31, 1024, 10000):
                with self.subTest(seed=seed, n=n):
                    np.testing.assert_allclose(generate_fractal_fast(n, seed=seed),
                                               generate_fractal(n, seed=seed), rtol=0, atol=1e-9)
    def test_invalid(self):
        for n in (True, np.bool_(True), 1.2, '1'):
            with self.assertRaises(TypeError): generate_fractal_fast(n, seed=0)
        for n in (-1, 1000001):
            with self.assertRaises(ValueError): generate_fractal_fast(n, seed=0)
        with self.assertRaises(ValueError): generate_fractal_fast(1, seed=None)
    def test_geometry(self):
        x,y=generate_fractal_fast(10000,seed=10)
        self.assertTrue(np.all(np.diff(x)>0))
        np.testing.assert_allclose(np.hypot(np.diff(x),np.diff(y)),1,rtol=0,atol=1e-11)
    def test_global_rng_isolation(self):
        a=np.random.get_state()
        generate_fractal_fast(100,seed=22)
        b=np.random.get_state()
        self.assertEqual(a[0],b[0])
        np.testing.assert_array_equal(a[1],b[1])
        self.assertEqual(a[2:],b[2:])
