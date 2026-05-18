# producer.py
import random
from faker import Faker
import pandas as pd

fake = Faker()
data = []

def generate_record():
    """Generate a fake record for plotting."""
    return {
        "city": fake.city(),
        "country": fake.country(),
        "x": random.uniform(0, 100),
        "y": random.uniform(0, 100),
        "value": random.randint(10, 1000),
        "timestamp": pd.Timestamp.now()
    }

def produce_data():
    """Generate and store new record."""
    record = generate_record()
    data.append(record)
    return record

def get_data():
    """Return all records as DataFrame."""
    return pd.DataFrame(data)
