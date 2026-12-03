import os
from pathlib import Path
import subprocess
import sys
import unittest


class DemoTests(unittest.TestCase):
    def test_offline_demo_shows_masking_removal_and_restoration(self):
        root = Path(__file__).resolve().parents[1]
        env = dict(os.environ)
        env.pop("PYTHONPATH", None)
        demo = subprocess.run([sys.executable, "scripts/run_demo.py"], cwd=root,
                              env=env, capture_output=True, text=True, check=True)
        original, stages = demo.stdout.split("OFFLINE MOCK INPUT\n")
        outbound, final = stages.split("RESTORED LOCAL OUTPUT\n")
        self.assertIn("evan.lane@example.test", original)
        for value in ("Evan Lane", "LT-48291"):
            self.assertNotIn(value, outbound)
            self.assertIn(value, final)
        for stage in (outbound, final):
            self.assertNotIn("evan.lane@example.test", stage)
        self.assertIn(":NAME:1]]", outbound)
        self.assertIn(":ASSET:1]]", outbound)
        self.assertNotIn("[[", final)
