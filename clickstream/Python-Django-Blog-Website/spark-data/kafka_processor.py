from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col, from_json, when, lit, expr
from pyspark.sql.types import StringType, StructType, StructField
from datetime import datetime

# --------------------
# CONFIGURATION
# --------------------
KAFKA_BOOTSTRAP_SERVERS = "kafka:9092"
KAFKA_TOPIC = "enriched"
HDFS_OUTPUT_PATH = "hdfs://namenode:9000/user/spark/kafka-stream-output"
CHECKPOINT_BASE = "/tmp/spark_checkpoint/kafka_to_hdfs/"

# --------------------
# SPARK SESSION
# --------------------
spark = SparkSession.builder \
    .appName("SnowplowKafkaToHDFSStream") \
    .getOrCreate()
spark.sparkContext.setLogLevel("WARN")

# --------------------
# READ FROM KAFKA
# --------------------
kafka_stream_df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS) \
    .option("subscribe", KAFKA_TOPIC) \
    .option("startingOffsets", "earliest") \
    .option("failOnDataLoss", "false") \
    .load()

# --------------------
# SCHEMAS
# --------------------

# event_label JSON schema
event_label_schema = StructType([
    StructField("slide_index", StringType(), True),
    StructField("view_time_ms", StringType(), True),
    StructField("view_time_seconds", StringType(), True),
    StructField("slide_category", StringType(), True),
    StructField("page_type", StringType(), True),
    StructField("userId", StringType(), True),
    StructField("url", StringType(), True),
    StructField("timestamp", StringType(), True),
])

# unstruct_event_json schema (nested)
unstruct_event_schema = StructType([
    StructField("schema", StringType(), True),
    StructField("data", StructType([
        StructField("schema", StringType(), True),
        StructField("data", StructType([
            StructField("targetUrl", StringType(), True),
            StructField("elementId", StringType(), True),
            StructField("elementClasses", StringType(), True),
            StructField("elementTarget", StringType(), True),
        ])),
    ])),
])

# --------------------
# PARSE FIELDS FROM RAW STRING
# --------------------
value_str_df = kafka_stream_df.selectExpr("CAST(value AS STRING) as raw_str")
split_df = value_str_df.withColumn("fields", split(col("raw_str"), "\t"))

parsed_df = split_df.select(
    col("fields").getItem(0).alias("app_id"),
    col("fields").getItem(1).alias("platform"),
    col("fields").getItem(4).alias("collector_tstamp"),
    col("fields").getItem(6).alias("derived_tstamp"),
    col("fields").getItem(7).alias("event_tstamp"),
    col("fields").getItem(10).alias("domain_userid"),
    col("fields").getItem(12).alias("network_userid"),
    col("fields").getItem(13).alias("page_url"),
    col("fields").getItem(48).alias("event_type"),
    when(col("fields").getItem(56) != "", col("fields").getItem(56)).otherwise(lit(None)).alias("event_label_raw"),
    col("fields").getItem(57).alias("unstruct_event_json"),
    col("fields").getItem(55).alias("contexts_json"),
    col("fields").getItem(58).alias("useragent"),
    col("fields").getItem(65).alias("timezone"),
    col("fields").getItem(66).alias("screen_width"),
    col("fields").getItem(67).alias("screen_height"),
    col("fields").getItem(79).alias("name_tracker"),
    col("fields").getItem(80).alias("version_tracker")
)

# --------------------
# PARSE JSON FIELDS
# --------------------
parsed_df = parsed_df \
    .withColumn("event_label_json", from_json(col("event_label_raw"), event_label_schema)) \
    .withColumn("unstruct_event_parsed", from_json(col("unstruct_event_json"), unstruct_event_schema)) \
    .withColumn("target_url", col("unstruct_event_parsed.data.data.targetUrl")) \
    .withColumn("interaction_domain", expr("parse_url(target_url, 'HOST')"))

# --------------------
# FINAL FLATTENED DATAFRAME
# --------------------
output_df = parsed_df.select(
    "app_id", "platform", "collector_tstamp", "derived_tstamp", "event_tstamp",
    "domain_userid", "network_userid", "page_url", "event_type",
    "unstruct_event_json", "target_url", "interaction_domain",  # <--- new
    "contexts_json", "useragent", "timezone",
    "screen_width", "screen_height", "name_tracker", "version_tracker",
    "event_label_raw", "event_label_json.*"
)

# --------------------
# FOREACH BATCH WRITE FUNCTION
# --------------------
def write_every_batch(batch_df, batch_id):
    print(f"\n[{datetime.now()}] ===> Starting write for batch {batch_id}")
    batch_df.show(truncate=False)
    batch_df.write \
        .mode("append") \
        .format("json") \
        .partitionBy("event_type") \
        .save(HDFS_OUTPUT_PATH)
    print(f"[{datetime.now()}] ===> Finished writing batch {batch_id}\n")

# --------------------
# WRITE STREAM TO HDFS
# --------------------
output_df.writeStream \
    .foreachBatch(write_every_batch) \
    .outputMode("append") \
    .option("checkpointLocation", CHECKPOINT_BASE + "parsed_write/") \
    .trigger(processingTime="1 second") \
    .start() \
    .awaitTermination()
