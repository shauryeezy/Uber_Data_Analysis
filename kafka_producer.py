import pandas as pd
import json
import time
from kafka import KafkaProducer
import os

# Configuration
KAFKA_TOPIC = "uber_ride_bookings"
KAFKA_BOOTSTRAP_SERVERS = 'localhost:9092'
INPUT_FILE = r'ncr_ride_bookings.csv'

def json_serializer(data):
    return json.dumps(data).encode('utf-8')

def stream_data():
    try:
        producer = KafkaProducer(
            bootstrap_servers=[KAFKA_BOOTSTRAP_SERVERS],
            value_serializer=json_serializer
        )
        print("Kafka Producer connected.")
    except Exception as e:
        print(f"Error connecting to Kafka: {e}")
        print("Verify that Docker containers are running.")
        return

    if not os.path.exists(INPUT_FILE):
        print(f"File {INPUT_FILE} not found.")
        return

    print(f"Reading data from {INPUT_FILE} and streaming to topic '{KAFKA_TOPIC}'...")
    
    # Read CSV
    chunk_size = 100  # Process in chunks to save memory
    for chunk in pd.read_csv(INPUT_FILE, chunksize=chunk_size):
        for index, row in chunk.iterrows():
            # Convert row to dict
            message = row.to_dict()
            
            # Send to Kafka
            producer.send(KAFKA_TOPIC, value=message)
            
            # Simulate streaming delay (optional, speed up for demo)
            # time.sleep(0.01) 
            
            if index % 1000 == 0:
                print(f"Sent {index} records...")
                
    print("Streaming complete.")
    producer.flush()

if __name__ == "__main__":
    stream_data()
