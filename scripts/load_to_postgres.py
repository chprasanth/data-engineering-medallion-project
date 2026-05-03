from pyspark.sql import SparkSession
   
spark = SparkSession.builder \
    .appName("Load to Postgres") \
    .config("spark.jars", "file:///C:/data-engineering-project/jars/postgresql-42.7.3.jar") \
    .getOrCreate()

df = spark.read.parquet("file:///C:/data-engineering-project/gold/daily_sales")

df.write \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://localhost:5432/mydb") \
    .option("dbtable", "daily_sales") \
    .option("user", "data_user") \
    .option("password", "Data@123") \
    .option("driver", "org.postgresql.Driver") \
    .mode("overwrite") \
    .save()

print("Loaded to PostgreSQL")