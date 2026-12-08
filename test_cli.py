import unittest,io,json
from unittest.mock import patch
from contextlib import redirect_stdout
from src.cli import main

class CLITests(unittest.TestCase):
    def test_cli(self):
        output=io.StringIO()
        with patch("sys.argv",["csu-sigma","--steps","17","--seed","42","--budget","10000"]), redirect_stdout(output):
            main()
        self.assertEqual(json.loads(output.getvalue())["plan"]["iterations"],17)
