from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark Session
spark = SparkSession.builder \
    .appName("TaxiETL") \
    .master("spark://spark:7077") \
    .config("spark.hadoop.fs.defaultFS", "hdfs://namenode:9000") \
    .getOrCreate()

print("Spark Started")

# Read CSV from HDFS
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("hdfs://namenode:9000/data/taxi/raw/yellow_taxi.csv")

print("CSV Loaded")

# Simple Cleaning
df = df.filter(col("trip_distance") > 0)

print("Cleaning Done")

# Write Parquet to HDFS
df.write \
    .mode("overwrite") \
    .parquet("hdfs://namenode:9000/data/taxi/processed/yellow_taxi_cleaned")

print("Write Done")

# Stop Spark
spark.stop()