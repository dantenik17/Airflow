import argparse
import os

from pyspark.sql import SparkSession


def parse_args():
    parser = argparse.ArgumentParser(description="Run a PySpark CSV-to-table ETL job.")
    parser.add_argument("--input", required=True, help="Input CSV file path")
    parser.add_argument("--database", required=True, help="Spark database name")
    parser.add_argument("--table", required=True, help="Spark table name")
    parser.add_argument("--hdfs-root", required=True, help="Root path for HDFS-like warehouse storage")
    return parser.parse_args()


def main():
    args = parse_args()
    warehouse_dir = args.hdfs_root
    db_location = os.path.join(warehouse_dir, f"{args.database}.db")

    spark = (
        SparkSession.builder
        .appName("spark_csv_to_hdfs_table")
        .config("spark.sql.warehouse.dir", warehouse_dir)
        .enableHiveSupport()
        .getOrCreate()
    )

    print(f"Reading CSV from {args.input}")
    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(args.input)
    )

    print(f"Creating database {args.database} at {db_location}")
    spark.sql(
        f"CREATE DATABASE IF NOT EXISTS {args.database} LOCATION '{db_location}'"
    )

    print(f"Writing table {args.database}.{args.table} to warehouse")
    df.write.mode("overwrite").saveAsTable(f"{args.database}.{args.table}")

    print("ETL job completed successfully.")
    spark.stop()


if __name__ == "__main__":
    main()
