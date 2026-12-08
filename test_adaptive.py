import unittest,random
import numpy as np
from src.adaptive import plan,walk
from src.fractal_generator import generate_fractal_fast

class AdaptiveTests(unittest.TestCase):
    def test_equivalence_and_geometry(self):
        for n in (0,1,17,1024,10000):
            for block in (1,7,1024,65536):
                x,y,p=walk(n,seed=42,max_block=block)
                ref=generate_fractal_fast(n,seed=42)
                np.testing.assert_allclose([x,y],ref,rtol=0,atol=1e-9)
                self.assertEqual(len(x),n+1)
                np.testing.assert_allclose(np.hypot(np.diff(x),np.diff(y)),1,rtol=0,atol=1e-11)
    def test_budget(self):
        n=1000; fixed=16*(n+1)+4096
        with self.assertRaises(MemoryError):plan(n,fixed+63)
        self.assertEqual(plan(n,fixed+64)["block"],1)
        p=plan(n,fixed+64*17)
        self.assertEqual(p["block"],17)
        self.assertEqual(p["mode"],"segmented")
        self.assertLessEqual(p["estimated_payload_bytes"],fixed+64*17)
    def test_invalid(self):
        for args in ((-1,10000,1),(1000001,10000,1),(1,-1,1),(1,10000,0)):
            with self.assertRaises(ValueError):plan(args[0],args[1],max_block=args[2])
        for bad in (True,1.2,"1"):
            with self.assertRaises(TypeError):plan(bad,10000)
        with self.assertRaises(ValueError):walk(1,seed=None)
    def test_seeded_fuzz(self):
        r=random.Random(666111)
        for _ in range(120):
            n=r.randrange(0,256);b=r.randrange(1,128);seed=r.randrange(2**32)
            budget=16*(n+1)+4096+64*b
            x,y,p=walk(n,seed=seed,budget_bytes=budget,max_block=b)
            self.assertLessEqual(p["estimated_payload_bytes"],budget)
            np.testing.assert_allclose([x,y],generate_fractal_fast(n,seed=seed),rtol=0,atol=1e-10)
