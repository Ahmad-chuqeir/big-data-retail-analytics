"""Compare Spark reports against the independent reference."""
import csv
from pathlib import Path


def verify(spark_dir='spark_results', reference_dir='reference_results'):
    for name in ('quality.csv','monthly_revenue.csv','category_revenue.csv','region_revenue.csv'):
        with (Path(spark_dir)/name).open(newline='', encoding='utf-8') as a, (Path(reference_dir)/name).open(newline='', encoding='utf-8') as b:
            if list(csv.reader(a)) != list(csv.reader(b)):
                raise AssertionError(f'Report mismatch: {name}')
        print(f'PASS: {name}')

if __name__ == '__main__':
    verify()
