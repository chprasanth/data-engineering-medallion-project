from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, lit

spark = SparkSession.builder \
    .appName("Customer SCD") \
    .getOrCreate()

df = spark.read.parquet(
    "file:///C:/Workspace/data-engineering-project/bronze/customer"
)

scd_df = df \
    .withColumn("start_date", current_timestamp()) \
    .withColumn("end_date", lit(None)) \
    .withColumn("is_current", lit(True))

scd_df.write.mode("overwrite").parquet(
    "file:///C:/Workspace/data-engineering-project/silver/customer"
)

print("Customer SCD completed")