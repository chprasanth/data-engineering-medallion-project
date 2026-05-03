from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

spark = SparkSession.builder \
    .appName("Gold Layer") \
    .getOrCreate()

df = spark.read.parquet(
    "C:/data-engineering-project/silver/sales"
)

gold_df = df.groupBy("order_date") \
    .agg(
        sum("amount").alias("total_sales"),
        count("order_id").alias("total_orders")
    )

gold_df.write.mode("overwrite").parquet(
    "C:/data-engineering-project/gold/daily_sales"
)
gold_df.show()

print("Gold aggregation completed")