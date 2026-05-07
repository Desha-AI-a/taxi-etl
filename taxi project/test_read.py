from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, max, min, count

spark = SparkSession.builder \
    .appName("TaxiAnalysis") \
    .getOrCreate()

# قراءة البيانات من HDFS
df = spark.read.parquet(
    "hdfs://namenode:9000/data/taxi/processed/yellow_taxi_cleaned"
)

print("========== FIRST 5 ROWS ==========")
df.show(5)

print("========== SCHEMA ==========")
df.printSchema()

# عدد الرحلات
print("========== TOTAL TRIPS ==========")
df.select(count("*")).show()

# متوسط سعر الرحلة
print("========== AVG FARE ==========")
df.select(avg("fare_amount")).show()

# أطول رحلة
print("========== MAX DISTANCE ==========")
df.select(max("trip_distance")).show()

# أقل رحلة
print("========== MIN DISTANCE ==========")
df.select(min("trip_distance")).show()

# عدد الرحلات لكل Vendor
print("========== TRIPS PER VENDOR ==========")

df.groupBy("VendorID") \
  .count() \
  .show()

# استخدام SQL
df.createOrReplaceTempView("taxi")

print("========== SQL QUERY ==========")

spark.sql("""
SELECT
    VendorID,
    AVG(fare_amount) AS avg_fare,
    COUNT(*) AS trips
FROM taxi
GROUP BY VendorID
ORDER BY trips DESC
""").show()

spark.stop()