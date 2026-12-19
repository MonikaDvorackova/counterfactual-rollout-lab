import subprocess, unittest, math
class Smoke(unittest.TestCase):
    def test_rollouts(self):
        cmd=['./build/rollout']
        output=subprocess.check_output(cmd,text=True)
        self.assertEqual(output,subprocess.check_output(cmd,text=True))
        rows=[dict(x.split('=') for x in line.split()) for line in output.splitlines()]
        self.assertEqual({float(r['intervention']) for r in rows},{-1.,0.,1.})
        for r in rows:
            self.assertEqual(int(r['horizon']),30)
            self.assertTrue(math.isfinite(float(r['rollout_rmse'])))
            self.assertGreater(float(r['rollout_rmse']),0)
