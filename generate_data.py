"""Generate synthetic sales transactions, exact duplicates and invalid quantities."""
import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

REGIONS = ('North', 'South', 'East', 'West')
CATEGORIES = ('Electronics', 'Clothing', 'Home', 'Sports', 'Books')
FIELDS = ('transaction_id', 'sale_date', 'region', 'category', 'quantity', 'unit_price_cents')

def generate(path, rows=1_000_000, seed=42):
    if rows < 1:
        raise ValueError('rows must be positive')
    rng = random.Random(seed)
    days = [(date(2025, 1, 1) + timedelta(days=i)).isoformat() for i in range(365)]
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        for i in range(1, rows + 1):
            record = (i, rng.choice(days), rng.choice(REGIONS), rng.choice(CATEGORIES),
                      rng.randint(1, 5), rng.randint(500, 30000))
            w.writerow(record)
            if i % 100 == 0:
                w.writerow(record)  # exact duplicate
            if i % 200 == 0:
                w.writerow((rows + i, *record[1:4], 0, record[5]))  # invalid quantity
    return rows + rows // 100 + rows // 200

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--rows', type=int, default=1_000_000)
    p.add_argument('--output', default='data/sales.csv')
    a = p.parse_args()
    print(f'Generated {generate(a.output, a.rows):,} raw records.')
