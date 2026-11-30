import csv
import tempfile
import unittest
from pathlib import Path
from generate_data import generate
from reference_analysis import analyze

class ReferenceTests(unittest.TestCase):
    def test_quality_and_consistent_totals(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertEqual(generate(root/'sales.csv', 1000), 1015)
            self.assertEqual(analyze(root/'sales.csv', root), (1015,5,10,1000))
            totals = []
            for name in ('monthly','category','region'):
                with (root/f'{name}_revenue.csv').open(newline='') as f:
                    rows = list(csv.DictReader(f))
                self.assertEqual(sum(int(r['transactions']) for r in rows), 1000)
                totals.append(sum(int(r['revenue_cents']) for r in rows))
            self.assertEqual(len(set(totals)), 1)
    def test_reproducibility(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            generate(root/'a.csv', 200)
            generate(root/'b.csv', 200)
            self.assertEqual((root/'a.csv').read_bytes(), (root/'b.csv').read_bytes())

if __name__ == '__main__':
    unittest.main()
