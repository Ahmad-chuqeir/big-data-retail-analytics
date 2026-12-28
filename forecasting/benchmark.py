"""One-day-ahead demand forecasts. Python 3.9+, standard library only."""
import random
import sqlite3
import csv
from pathlib import Path

def simulate():
    rng = random.Random(42)
    for day in range(364):
        demand = 100 + 0.1*day + [12,8,2,0,9,38,44][day%7]
        yield day, round(demand + rng.gauss(0,6))

def evaluate(rows):
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE demand(day INTEGER PRIMARY KEY, units INTEGER)')
        db.executemany('INSERT INTO demand VALUES (?,?)', rows)
        return db.execute(Path(__file__).with_name('forecast.sql').read_text()).fetchall()

def scores(rows):
    for i, method in enumerate(['Yesterday','Last week','Four-week weekday mean'],2):
        errors = [abs(row[1]-row[i]) for row in rows]
        yield method, sum(errors)/len(errors)

if __name__ == '__main__':
    results = evaluate(simulate())
    assert len(results)==84
    with open('predictions.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['day','actual','yesterday','last_week','weekday_mean'])
        writer.writerows(results)
    for name, mae in scores(results):
        print(f'{name:26} {mae:.2f}')
