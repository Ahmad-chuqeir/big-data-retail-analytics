"""Generate portfolio charts from the small aggregated CSV reports."""
import argparse
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def plot(source, output):
    source, output = Path(source), Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for filename, key, title in [('monthly_revenue','month','Monthly sales revenue'),
                                 ('category_revenue','category','Revenue by product category'),
                                 ('region_revenue','region','Revenue by region')]:
        with (source / (filename + '.csv')).open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        labels = [r[key] for r in rows]
        values = [int(r['revenue_cents']) / 100_000_000 for r in rows]
        fig, ax = plt.subplots(figsize=(8,4.2), layout='constrained')
        if key == 'month':
            ax.plot(labels, values, marker='o', linewidth=2)
            ax.tick_params(axis='x', rotation=45)
        else:
            ax.bar(labels, values)
        ax.set_title(title + ' | synthetic data')
        ax.set_ylabel('Revenue (million EUR)')
        ax.grid(axis='y', alpha=.25)
        fig.savefig(output / (filename + '.png'), dpi=150)
        plt.close(fig)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--source', default='spark_results')
    p.add_argument('--output', default='.')
    a = p.parse_args()
    plot(a.source, a.output)
