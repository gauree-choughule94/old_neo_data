import json
import time
import requests
from kafka import KafkaProducer

KAFKA_BROKER = "kafka:9092"
TOPIC = "users_topic"

# Retry until Kafka is ready
def create_producer():
    while True:
        try:
            producer = KafkaProducer(
                bootstrap_servers=KAFKA_BROKER,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
            print("Connected to Kafka ✅")
            return producer
        except Exception as e:
            print("Waiting for Kafka...", e)
            time.sleep(5)

producer = create_producer()

while True:
    try:
        res = requests.get("https://jsonplaceholder.typicode.com/users")
        users = res.json()

        for user in users:
            producer.send(TOPIC, value=user)
            print("Sent:", user["name"])

        time.sleep(10)

    except Exception as e:
        print("Error:", e)
        time.sleep(5)