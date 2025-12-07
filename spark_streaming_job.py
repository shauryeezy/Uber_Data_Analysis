from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, to_date
from pyspark.sql.types import StructType, StructField, StringType, DoubleType
import os

# Define Schema based on CSV columns 
# (Simplifying schema for demo, ensure all critical cols are here)
schema = StructType([
    StructField("Date", StringType(), True),
    StructField("Time", StringType(), True),
    StructField("Booking ID", StringType(), True),
    StructField("Booking Status", StringType(), True),
    StructField("Customer ID", StringType(), True),
    StructField("Vehicle Type", StringType(), True),
    StructField("Pickup Location", StringType(), True),
    StructField("Drop Location", StringType(), True),
    StructField("Booking Value", StringType(), True), # Often read as string initially
    StructField("Ride Distance", StringType(), True),
    StructField("Payment Method", StringType(), True)
])

def process_stream():
    # Initialize Spark Session with Kafka package
    # Note: User must supply the correct package version for their Spark installation
    # Defaulting to a common one for Spark 3.x
    spark = SparkSession.builder \
        .appName("UberRideStreaming") \
        .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    print("Spark Session created. Reading from Kafka...")

    # Determine Kafka Server (Docker vs Local)
    kafka_server = os.getenv("KAFKA_BOOTSTRAP_SERVER", "localhost:9092")
    print(f"Connecting to Kafka at: {kafka_server}")

    # Read from Kafka
    df_raw = spark \
        .readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", kafka_server) \
        .option("subscribe", "uber_ride_bookings") \
        .option("startingOffsets", "earliest") \
        .load()

    # Parse JSON
    df_parsed = df_raw.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

    # --- Data Cleaning ---
    # 1. Cast Numerics (Handling non-numeric gracefully usually requires more logic, here we simply cast)
    df_cleaned = df_parsed \
        .withColumn("Booking Value", col("Booking Value").cast(DoubleType())) \
        .withColumn("Ride Distance", col("Ride Distance").cast(DoubleType())) \
        .fillna(0, subset=["Booking Value", "Ride Distance"])

    # --- Output ---
    # In a real pipeline, we might write to a database or Data Lake
    # Here we write to console for debugging or CSV/Parquet for storage
    
    # Writing to console to verify stream
    query = df_cleaned \
        .writeStream \
        .outputMode("append") \
        .format("console") \
        .option("truncate", "false") \
        .start()

    query.awaitTermination()

if __name__ == "__main__":
    process_stream()
