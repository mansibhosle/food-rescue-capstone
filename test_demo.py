import unittest
import numpy as np
from run import generate,validate,allocate,greedy
class PipelineTests(unittest.TestCase):
    def test_clean(self):
        clean,bad=validate(generate())
        self.assertEqual(len(clean),400)
        self.assertEqual(len(bad),2)
        self.assertFalse(clean.duplicated(["week","pantry"]).any())
    def test_supply(self):
        d=np.array([100.,200.,300.]);x=allocate(d,300.)
        self.assertLessEqual(x.sum(),300.+1e-6)
        self.assertTrue(np.all(x<=d+1e-6))
        self.assertTrue(np.all(x>=0))
    def test_equity(self):
        d=np.array([100.,200.,300.]);x=allocate(d,300.)
        self.assertAlmostEqual(min(x/d),.5,places=6)
        self.assertGreater(min(x/d),min(greedy(d,300.)/d))
    def test_zero_supply(self):
        self.assertTrue(np.allclose(allocate([100,200],0),0))
    def test_full_supply(self):
        self.assertTrue(np.allclose(allocate([100,200],400),[100,200]))
    def test_bad_demand(self):
        with self.assertRaises(ValueError): allocate([0,100],20)
if __name__=="__main__": unittest.main()
