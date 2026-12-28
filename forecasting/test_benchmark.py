import unittest
from benchmark import evaluate, simulate, scores

class ForecastTest(unittest.TestCase):
    def test_windows(self):
        rows=evaluate((i,i) for i in range(364))
        self.assertEqual(rows[0],(280,280,279,273,262.5))
        self.assertEqual(len(rows),84)

    def test_no_future_data(self):
        rows=list(simulate())
        changed=[(i,x+500 if i>=320 else x) for i,x in rows]
        self.assertEqual([r[2:] for r in evaluate(rows)[:41]],
                         [r[2:] for r in evaluate(changed)[:41]])

    def test_weekly_cycle(self):
        metrics=list(scores(evaluate((i,i%7) for i in range(364))))
        self.assertEqual(metrics[1][1],0)
        self.assertEqual(metrics[2][1],0)
