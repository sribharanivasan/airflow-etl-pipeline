import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import sales_etl


class TestSalesETL(unittest.TestCase):
    def test_module_exposes_pipeline_callables(self):
        self.assertTrue(callable(sales_etl.run_etl))
        self.assertTrue(callable(sales_etl.report_summary))


if __name__ == "__main__":
    unittest.main()
