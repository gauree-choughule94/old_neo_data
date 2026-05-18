from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ReadUnknownSchemaParquet") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# Read parquet with automatic schema inference
df = spark.read \
    .option("recursiveFileLookup", "true") \
    .json("hdfs://namenode:9000/user/spark/kafka-stream-output/event_type=__HIVE_DEFAULT_PARTITION__")

print("Inferred Schema:")
df.printSchema()

print("Sample Records:")
df.show(truncate=False, n=20)
