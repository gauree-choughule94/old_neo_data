FROM python:3.10-slim

WORKDIR /app

# Install Java (required for Spark)
RUN apt-get update && apt-get install -y openjdk-17-jdk curl && \
    apt-get clean

ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy code
COPY producer.py .
COPY spark_consumer.py .

# Run both producer + spark
CMD sh -c "python producer.py & python spark_consumer.py"