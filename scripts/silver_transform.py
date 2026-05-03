from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number, col

spark = SparkSession.builder \
    .appName("Silver Transform") \
    .getOrCreate()

df = spark.read.parquet(
    "C:/data-engineering-project/bronze/sales"
)

window = Window.partitionBy("order_id").orderBy(col("updated_at").desc())

# df_dedup = df.withColumn(
    # "row_num",
    # row_number().over(window)
# ).filter("row_num = 1").drop("row_num")

# ctrl + shift +q for commenting in notepad++

df_dedup = df.withColumn(
    "row_num",
    row_number().over(window)
).filter("row_num = 1")

df_dedup.write.mode("overwrite").parquet(
    "C:/data-engineering-project/silver/sales"
)
df_dedup.show()






print("Silver transform completed")