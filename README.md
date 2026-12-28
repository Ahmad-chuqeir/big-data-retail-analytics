# Big Data Retail Analytics with Apache Spark

A portfolio learning project for a Data Science master's student at HTW Dresden. This is a new AI-assisted practice project, not a university submission or a production system. All transactions are synthetic and reproducible; no real customer data is included.

## Explore the work

| Project | Question | Tools |
| --- | --- | --- |
| [Retail ETL](#objective) | How can we validate revenue reports across two implementations? | PySpark, Parquet, SQLite |
| [Demand forecasting](forecasting/) | Which baseline gives the smallest next-day error? | Python, SQL window functions |

### Forecasting results

On **84 rolling test days**, the four-week weekday average reduced mean absolute error from **15.02 to 5.49 units** compared with yesterday’s sales. The previous week's same-day forecast scored 7.52. The benchmark uses its own synthetic daily series with a weekly pattern, independent of the Spark transactions.

[Method and tests](forecasting/) · [SQL](forecasting/forecast.sql) · [Daily predictions](forecasting/predictions.csv)

## Objective

Build an ETL pipeline to process one million valid sales transactions, remove duplicates and invalid records, store cleaned data in Parquet, and produce SQL reports by month, region and product category.

## Architecture

```mermaid
flowchart LR
    A[Synthetic CSV generator] --> B[PySpark typed ingestion]
    B --> C[Filter invalid rows and deduplicate]
    C --> D[Partitioned Parquet]
    C --> E[Spark SQL aggregations]
    E --> F[CSV reports and charts]
    A --> G[SQLite reference]
    G --> H[Compare reports]
    E --> H
```

The Spark implementation uses a typed schema, DataFrame transformations, deduplication, integer-cent revenue calculations and month-based Parquet partitioning. Only small aggregated reports are collected on the driver. The default configuration runs Spark locally; it is not evidence of multi-node cluster performance.

## Run locally

Python 3.10+ and Java 17 or 21 are recommended for the pinned PySpark version. Install dependencies in a virtual environment. From the repository directory:

```bash
python -m pip install -r requirements.txt
python generate_data.py
python spark_pipeline.py --master 'local[4]'
python reference_analysis.py
python verify_results.py
python plot_results.py --source spark_results
python -m unittest -v
```

On Windows Command Prompt use `--master "local[4]"` (double quotes). For a quick trial, first run `python generate_data.py --rows 10000`, then use the same remaining commands. Run the default generator again to reproduce the full-size results. Generated data and Parquet output are ignored by Git. The reference analysis requires only Python's standard library; plotting also requires Matplotlib.

## Data quality: one-million-row experiment

| Metric | Rows |
|---|---:|
| Raw records | 1,015,000 |
| Invalid records | 5,000 |
| Exact duplicates | 10,000 |
| Clean transactions | 1,000,000 |

The invalid rows have zero quantity. Duplicates are exact copies. The generator uses a fixed random seed (42). Revenue is calculated as quantity multiplied by unit price in integer cents. The sample does not model real seasonal or regional demand.

## Example reports

The included CSV reports and charts were generated from the full-size dataset using the independent SQLite reference implementation. The generator, reference aggregation and two unit tests were successfully executed. Python files were syntax-checked. **PySpark could not be installed in the preparation environment; the Spark job and the cross-engine verification have not yet been executed.** Run the Spark pipeline and verification locally before claiming successful Spark execution.

### Monthly revenue

![Monthly revenue](monthly_revenue.png)

### Revenue by category

![Revenue by category](category_revenue.png)

### Revenue by region

![Revenue by region](region_revenue.png)

## Repository files

- `generate_data.py` — deterministic synthetic CSV generation
- `spark_pipeline.py` — Spark ETL, Parquet output and SQL aggregation
- `reference_analysis.py` — independent SQLite analysis
- `verify_results.py` — compare Spark and reference reports
- `test_pipeline.py` — reference quality and reproducibility tests
- `plot_results.py` — chart generation from report CSVs
- `quality.csv`, `*_revenue.csv` — included reference results
- `*_revenue.png` — included reference charts
- `requirements.txt` — Python dependencies

## Further experiments

Compare Spark query plans across partition counts and measure runtime on a fixed dataset. For forecasting, introduce a sudden demand shift and measure how quickly each method adapts.

## Related projects

[Time-series analysis with synthetic spheroid data](https://github.com/Ahmad-chuqeir/tumor-spheroid-relapse-demo) · [Numerical methods in MATLAB](https://github.com/Ahmad-chuqeir/numerical-ode-solvers-matlab)
