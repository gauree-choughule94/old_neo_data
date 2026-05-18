from kafka import KafkaConsumer
import logging
import snappy
import os

# Configuration
KAFKA_SERVER = 'localhost:29092'
TOPIC_NAME = 'enriched'
LOG_FILE = 'enriched_kafka.log'

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def consume_messages():
    try:
        consumer = KafkaConsumer(
            TOPIC_NAME,
            bootstrap_servers=[KAFKA_SERVER],
            auto_offset_reset='earliest',
            group_id='enriched-logger-group',
            # Snappy is handled at Kafka level, so no need for manual decompression unless messages are compressed inside value
            value_deserializer=lambda x: x  # Get raw bytes
        )

        logging.info(f"Consuming enriched topic: {TOPIC_NAME}")
        print(f"Listening to '{TOPIC_NAME}'... Logging to {LOG_FILE}")

        for message in consumer:
            try:
                # Attempt to decompress via Snappy (optional, depending on Kafka config)
                decompressed = snappy.uncompress(message.value)
                decoded = decompressed.decode('utf-8', errors='replace')
            except Exception:
                # If not compressed individually, fallback
                decoded = message.value.decode('utf-8', errors='replace')

            log_message = f"Offset: {message.offset} | Partition: {message.partition} | Key: {message.key} | Value: {decoded}"
            print(log_message)
            logging.info(log_message)

    except Exception as e:
        logging.error(f"Error in consumer: {e}")
        print(f"Error: {e}")
    finally:
        if 'consumer' in locals():
            consumer.close()
        logging.info("Consumer stopped")

if __name__ == "__main__":
    consume_messages()
