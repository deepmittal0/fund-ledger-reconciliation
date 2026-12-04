"""Exercise the command-line report with isolated synthetic input."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReportRegression(unittest.TestCase):
    def test_edge_case(self):
        with tempfile.TemporaryDirectory() as work:
            project = Path(work)
            shutil.copytree(ROOT / "src", project / "src")
            data = project / "data"
            data.mkdir()
            (data / "ledger_a.csv").write_text("transaction_id,date_a,amount_a\nA,2025-01-01,5\nA,2025-01-01,7\n")
            (data / "ledger_b.csv").write_text("transaction_id,date_b,amount_b\nA,2025-01-01,5\n")
            result = subprocess.run([sys.executable, project / "src/reconcile.py"], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("one-to-one", result.stderr)
            self.assertFalse((project / "reports/reconciliation.csv").exists())
