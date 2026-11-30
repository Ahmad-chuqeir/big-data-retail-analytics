"""Independent SQLite reference for checking the Spark SQL results."""
import argparse
import csv
import sqlite3
from datetime import date
from pathlib import Path
from generate_data import REGIONS, CATEGORIES


def analyze(input_path, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    raw = invalid = valid = 0
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE sales(id INTEGER PRIMARY KEY, month TEXT, region TEXT, category TEXT, revenue_cents INTEGER)')
        batch = []
        with open(input_path, newline='', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                raw += 1
                try:
                    i, q, p = (int(row[k]) for k in ('transaction_id','quantity','unit_price_cents'))
                    month = date.fromisoformat(row['sale_date']).isoformat()[:7]
                    if min(i, q, p) <= 0 or row['region'] not in REGIONS or row['category'] not in CATEGORIES:
                        raise ValueError('invalid record')
                except (ValueError, TypeError, KeyError):
                    invalid += 1
                    continue
                valid += 1
                batch.append((i, month, row['region'], row['category'], q*p))
                if len(batch) == 10000:
                    db.executemany('INSERT OR IGNORE INTO sales VALUES (?,?,?,?,?)', batch)
                    batch.clear()
        db.executemany('INSERT OR IGNORE INTO sales VALUES (?,?,?,?,?)', batch)
        clean = db.execute('SELECT COUNT(*) FROM sales').fetchone()[0]
        for field in ('month', 'category', 'region'):
            name = 'monthly' if field == 'month' else field
            rows = db.execute(f'SELECT {field}, COUNT(*), SUM(revenue_cents) FROM sales GROUP BY {field} ORDER BY {field}')
            with (output / f'{name}_revenue.csv').open('w', newline='', encoding='utf-8') as f:
                w = csv.writer(f)
                w.writerow([field,'transactions','revenue_cents'])
                w.writerows(rows)
        with (output / 'quality.csv').open('w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['metric','count'])
            w.writerows([('raw',raw),('invalid',invalid),('duplicates',valid-clean),('clean',clean)])
    return raw, invalid, valid-clean, clean

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--input', default='data/sales.csv')
    p.add_argument('--output', default='reference_results')
    a = p.parse_args()
    print('raw, invalid, duplicates, clean:', analyze(a.input, a.output))
