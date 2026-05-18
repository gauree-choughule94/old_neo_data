# Import necessary libraries
from confluent_kafka import Consumer, KafkaException, KafkaError
import sys
# Removed json import as it's no longer needed for text output

# Kafka consumer configuration
# Replace 'localhost:9092' with your Kafka broker address if it's different
# For Docker Compose, 'kafka:9092' is the internal service name,
# but if running this script outside Docker, it should be 'localhost:9092'
# if you've exposed Kafka's port.
KAFKA_BOOTSTRAP_SERVERS = 'localhost:9092' # Removed 'http://' prefix
KAFKA_TOPIC = 'enriched' # Default Snowplow raw events topic
CONSUMER_GROUP_ID = 'clickstream-enriched-consumers' # A unique group ID for your consumer

# Output text file configuration
OUTPUT_TEXT_FILE = 'kafka_events.txt' # Name of the text file to write to

# Consumer configuration
# 'bootstrap.servers': Kafka broker(s) to connect to.
# 'group.id': Consumer group ID. All consumers with the same group ID belong to the same group.
# 'auto.offset.reset': What to do when there is no initial offset in Kafka or if the current offset does not exist any more on the server.
#                      'earliest' means start reading from the beginning of the topic.
# 'enable.auto.commit': Automatically commit offsets periodically.
conf = {
    'bootstrap.servers': KAFKA_BOOTSTRAP_SERVERS,
    'group.id': CONSUMER_GROUP_ID,
    'auto.offset.reset': 'earliest',
    'enable.auto.commit': True,
    'session.timeout.ms': 6000, # Max time between heartbeats
    'default.topic.config': {'auto.offset.reset': 'earliest'}
}

# Create Consumer instance
# The 'Consumer' object is used to consume messages from Kafka topics.
consumer = Consumer(conf)

def consume_events():
    """
    Consumes messages from the specified Kafka topic and prints them,
    also writing them to a text file.
    """
    # Open the text file in append mode.
    # 'a' mode creates the file if it doesn't exist, and appends to it if it does.
    # 'encoding='utf-8'' ensures proper handling of various characters.
    try:
        with open(OUTPUT_TEXT_FILE, 'a', encoding='utf-8') as f:
            # Subscribe to the Kafka topic
            # The consumer will start receiving messages from this topic.
            consumer.subscribe([KAFKA_TOPIC])

            print(f"Subscribed to Kafka topic: {KAFKA_TOPIC}")
            print(f"Writing events to: {OUTPUT_TEXT_FILE}")
            print("Waiting for messages... (Press Ctrl+C to exit)")

            while True:
                # Poll for messages with a timeout.
                # poll() returns a Message object, or None if no message is available within the timeout.
                msg = consumer.poll(timeout=1.0) # Poll for 1 second

                if msg is None:
                    # No message available within the timeout period
                    continue
                if msg.error():
                    # Handle error cases
                    if msg.error().code() == KafkaError._PARTITION_EOF:
                        # End of partition event - not an actual error, but informative
                        sys.stderr.write(f'%% {msg.topic()} [{msg.partition()}] reached end offset {msg.offset()}\n')
                    elif msg.error():
                        # Other Kafka errors
                        raise KafkaException(msg.error())
                else:
                    # Message successfully received
                    # Decode message key and value
                    key = msg.key().decode('utf-8') if msg.key() else "None" # Ensure key is a string or "None"
                    value = msg.value().decode('utf-8') # Assuming UTF-8 encoded string data

                    print(f"Received message: Topic='{msg.topic()}', Partition={msg.partition()}, Offset={msg.offset()}")
                    print(f"Key: {key}")
                    print(f"Value: {value}")

                    # Write the event data to the text file
                    # You can customize the format as needed. Here, it writes key and value.
                    f.write(f"Topic: {msg.topic()}, Partition: {msg.partition()}, Offset: {msg.offset()}\n")
                    f.write(f"Key: {key}\n")
                    f.write(f"Value: {value}\n")
                    f.write("-" * 30 + "\n") # Separator for readability
                    f.flush() # Ensure data is written to disk immediately

    except KeyboardInterrupt:
        # Handle Ctrl+C to gracefully exit
        sys.stderr.write('%% Aborted by user\n')
    except Exception as e:
        # Catch any other unexpected errors
        sys.stderr.write(f"An error occurred: {e}\n")
    finally:
        # Close down consumer to commit final offsets.
        consumer.close()
        print("Consumer closed.")

if __name__ == "__main__":
    # Ensure the 'confluent-kafka' library is installed:
    # pip install confluent-kafka

    # To run this script:
    # 1. Make sure your Kafka container is running and accessible (e.g., `docker-compose up -d kafka`).
    # 2. Run this Python script: `python your_consumer_script.py`
    # 3. Generate some Snowplow events by interacting with your Django apps.
    consume_events()
