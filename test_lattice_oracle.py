"""Independent integer-lattice oracle; no calls to historical walk implementation."""
import unittest
import numpy as np
from src.adaptive import walk, plan

class LatticeOracleTests(unittest.TestCase):
    def test_exact_lattice_oracle(self):
        for seed in (0, 42, 666111, 20261208):
            for n in (1, 31, 257, 4097, 65537):
                directions=np.random.default_rng(seed).integers(0,3,size=n)
                x2=np.r_[0,np.cumsum(np.where(directions==0,2,1),dtype=np.int64)]
                yunit=np.r_[0,np.cumsum(np.where(directions==1,1,np.where(directions==2,-1,0)),dtype=np.int64)]
                for block in (13,1024,65536):
                    x,y,p=walk(n,seed=seed,max_block=block)
                    np.testing.assert_allclose(2*x,x2,rtol=0,atol=1e-10)
                    np.testing.assert_allclose(y,np.sqrt(3)/2*yunit,rtol=0,atol=1e-8)
                    self.assertEqual(len(x),n+1)
                    self.assertLessEqual(p["block"],block)
    def test_budget_boundaries(self):
        for n in (0,1,31,257,65537,1000000):
            fixed=16*(n+1)+4096
            minimum=fixed+(64 if n else 0)
            with self.assertRaises(MemoryError): plan(n,minimum-1)
            self.assertLessEqual(plan(n,minimum)["estimated_payload_bytes"],minimum)
            for b in (1,7,63,64,65):
                receipt=plan(n,fixed+64*b)
                self.assertLessEqual(receipt["estimated_payload_bytes"],fixed+64*b)
    def test_finite_and_step_norm(self):
        x,y,_=walk(100000,seed=77,max_block=113)
        self.assertTrue(np.isfinite(x).all() and np.isfinite(y).all())
        np.testing.assert_allclose(np.hypot(np.diff(x),np.diff(y)),1,rtol=0,atol=1e-10)
