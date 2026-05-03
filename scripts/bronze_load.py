from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, date_sub

spark = SparkSession.builder \
    .appName("Bronze Load") \
    .getOrCreate()

df = spark.read.csv(
    "C:/data-engineering-project/data/sales_data.csv",
    header=True,
    inferSchema=True
)

df = df.withColumn("ingestion_time", current_timestamp())
# from pyspark.sql.functions import current_date

# df = df.filter(
    # col("order_date") >= date_sub(current_date(), 5)
# )

df.write.mode("overwrite").parquet(
    "C:/data-engineering-project/bronze/sales"
)
df.show()


# Customer raw
customer_df = spark.read.csv(
    "file:///C:/Workspace/data-engineering-project/data/customer_data.csv",
    header=True,
    inferSchema=True
)

customer_df = customer_df.withColumn(
    "ingestion_time",
    current_timestamp()
)

customer_df.write.mode("overwrite").parquet(
    "file:///C:/Workspace/data-engineering-project/bronze/customer"
)

print("Bronze load completed")