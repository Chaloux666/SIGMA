import unittest,io,json
from unittest.mock import patch
from contextlib import redirect_stdout
from src.cli import main
from src.adaptive import walk

class CLITests(unittest.TestCase):
    def test_cli(self):
        cases = [(0, 4112), (17, 10000), (17, 16 * 18 + 4096 + 64 * 3),
                 (65537, 64 * 1024 * 1024)]
        for steps, budget in cases:
            with self.subTest(steps=steps, budget=budget):
                x, y, receipt = walk(steps, seed=42, budget_bytes=budget)
                output = io.StringIO()
                args = ["csu-sigma", "--steps", str(steps), "--seed", "42",
                        "--budget", str(budget)]
                with patch("sys.argv", args), redirect_stdout(output):
                    main()
                self.assertEqual(json.loads(output.getvalue()), {
                    "plan": receipt,
                    "endpoint": [x[-1], y[-1]],
                })
