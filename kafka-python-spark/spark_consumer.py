# import time
# from pyspark.sql import SparkSession
# from pyspark.sql.functions import col, from_json
# from pyspark.sql.types import StructType, StringType

# # Wait for Kafka
# while True:
#     try:
#         spark = SparkSession.builder.appName("SimpleApp").getOrCreate()
#         break
#     except:
#         print("Waiting for Spark...")
#         time.sleep(5)

# spark.sparkContext.setLogLevel("ERROR")

# schema = StructType() \
#     .add("id", StringType()) \
#     .add("name", StringType()) \
#     .add("username", StringType()) \
#     .add("email", StringType())

# # Retry Kafka connection
# while True:
#     try:
#         df = spark.readStream \
#             .format("kafka") \
#             .option("kafka.bootstrap.servers", "kafka:9092") \
#             .option("subscribe", "users_topic") \
#             .option("kafka.group.id", "spark-consumer-group") \
#             .load()
#         break
#     except Exception as e:
#         print("Waiting for Kafka in Spark...", e)
#         time.sleep(5)

# json_df = df.selectExpr("CAST(value AS STRING)")

# parsed = json_df.select(
#     from_json(col("value"), schema).alias("data")
# ).select("data.*")

# query = parsed.writeStream \
#     .format("console") \
#     .outputMode("append") \
#     .start()

# query.awaitTermination()

import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, current_timestamp
from pyspark.sql.types import StructType, StringType

# Start Spark
spark = SparkSession.builder \
    .appName("KafkaSparkStreaming") \
    .config("spark.ui.port", "4040") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Schema
schema = StructType() \
    .add("id", StringType()) \
    .add("name", StringType()) \
    .add("username", StringType()) \
    .add("email", StringType())

# Retry Kafka connection
while True:
    try:
        df = spark.readStream \
            .format("kafka") \
            .option("kafka.bootstrap.servers", "kafka:9092") \
            .option("subscribe", "users_topic") \
            .option("startingOffsets", "latest") \
            .load()
        break
    except Exception as e:
        print("Waiting for Kafka...", e)
        time.sleep(5)

# Convert Kafka value → string
json_df = df.selectExpr("CAST(value AS STRING)")

# Parse JSON + add timestamp
parsed_df = json_df \
    .select(from_json(col("value"), schema).alias("data")) \
    .select("data.*") \
    .withColumn("event_time", current_timestamp())

# ✅ Watermark + Deduplication
dedup_df = parsed_df \
    .withWatermark("event_time", "1 minute") \
    .dropDuplicates(["id"])

# ✅ Single streaming query (IMPORTANT)
query = dedup_df.writeStream \
    .format("console") \
    .outputMode("append") \
    .option("checkpointLocation", "/tmp/checkpoint") \
    .trigger(processingTime="5 seconds") \
    .option("truncate", False) \
    .start()

query.awaitTermination()