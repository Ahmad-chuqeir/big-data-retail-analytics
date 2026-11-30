"""Local Spark ETL: typed CSV -> cleaned Parquet -> SQL reports."""
import argparse
import csv
from pathlib import Path
from pyspark.sql import SparkSession, functions as F, types as T

SCHEMA = T.StructType([
    T.StructField('transaction_id', T.LongType()),
    T.StructField('sale_date', T.DateType()),
    T.StructField('region', T.StringType()),
    T.StructField('category', T.StringType()),
    T.StructField('quantity', T.IntegerType()),
    T.StructField('unit_price_cents', T.IntegerType()),
])

QUERIES = {
    'monthly_revenue': '''SELECT month, COUNT(*) AS transactions,
        SUM(revenue_cents) AS revenue_cents FROM sales GROUP BY month ORDER BY month''',
    'category_revenue': '''SELECT category, COUNT(*) AS transactions,
        SUM(revenue_cents) AS revenue_cents FROM sales GROUP BY category ORDER BY category''',
    'region_revenue': '''SELECT region, COUNT(*) AS transactions,
        SUM(revenue_cents) AS revenue_cents FROM sales GROUP BY region ORDER BY region''',
}

def run(input_path, output, master):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    spark = (SparkSession.builder.appName('RetailSalesAnalytics').master(master)
             .config('spark.sql.shuffle.partitions', '8').getOrCreate())
    try:
        raw = spark.read.option('header', True).option('dateFormat', 'yyyy-MM-dd').schema(SCHEMA).csv(input_path)
        valid = raw.filter((F.col('transaction_id') > 0) & F.col('sale_date').isNotNull()
                           & F.col('region').isin('North','South','East','West')
                           & F.col('category').isin('Electronics','Clothing','Home','Sports','Books')
                           & (F.col('quantity') > 0) & (F.col('unit_price_cents') > 0))
        raw_count = raw.count()
        valid_count = valid.count()
        # Synthetic duplicates are exact copies; no conflicting IDs are generated.
        clean = (valid.dropDuplicates(['transaction_id'])
                 .withColumn('month', F.date_format('sale_date', 'yyyy-MM'))
                 .withColumn('revenue_cents', F.col('quantity').cast('long') * F.col('unit_price_cents'))
                 .cache())
        clean_count = clean.count()
        clean.write.mode('overwrite').partitionBy('month').parquet(str(output / 'sales_parquet'))
        clean.createOrReplaceTempView('sales')
        # Only the small aggregated reports are collected on the driver.
        for name, query in QUERIES.items():
            df = spark.sql(query)
            with (output / (name + '.csv')).open('w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(df.columns)
                writer.writerows(df.collect())
        with (output / 'quality.csv').open('w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['metric', 'count'])
            w.writerows([('raw', raw_count), ('invalid', raw_count-valid_count),
                         ('duplicates', valid_count-clean_count), ('clean', clean_count)])
        clean.unpersist()
        print(f'Processed {raw_count:,} raw rows; retained {clean_count:,}.')
    finally:
        spark.stop()

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--input', default='data/sales.csv')
    p.add_argument('--output', default='spark_results')
    p.add_argument('--master', default='local[*]')
    a = p.parse_args()
    run(a.input, a.output, a.master)
