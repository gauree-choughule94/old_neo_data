from pyspark.sql import SparkSession

# Step 1: Create Spark Session
spark = SparkSession.builder \
    .appName("JDBC Example") \
    .config("spark.jars.packages", "mysql:mysql-connector-java:8.0.33") \
    .getOrCreate()

# Step 2: Read from MySQL
df_jdbc_sql = spark.read.format("jdbc") \
    .option("url", "jdbc:mysql://localhost/my_db1") \
    .option("dbtable", "clients1") \
    .option("user", "root") \
    .option("password", "p@ssw0rd") \
    .option("driver", "com.mysql.cj.jdbc.Driver") \
    .load()

# Step 3: Show Data
df_jdbc_sql.show()

# copying data from one table to another(clients1_target) in the same database
df_jdbc_sql.write.format("jdbc") \
    .option("url", "jdbc:mysql://localhost/my_db1") \
    .option("dbtable", "clients1_target") \
    .option("user", "root") \
    .option("password", "p@ssw0rd") \
    .option("driver", "com.mysql.cj.jdbc.Driver") \
    .mode("append") \
    .save()
print("Data copied successfully!")