# Uber Real-Time Data Pipeline

## Overview
This project implements a real-time data streaming pipeline for Uber ride booking data using Apache Kafka and Apache Spark Structured Streaming. It is designed to simulate the ingestion, processing, and analysis of high-velocity ride data.

## Architecture
The pipeline consists of three main components:
1.  **Data Ingestion (Producer)**: A Python script (`kafka_producer.py`) reads ride booking data from a CSV file and simulates a real-time stream by pushing records to a Kafka topic.
2.  **Message Broker (Kafka)**: specific Kafka topic `uber_ride_bookings` acts as the buffer and decoupling layer between the producer and consumer.
3.  **Stream Processing (Spark)**: A PySpark application (`spark_streaming_job.py`) consumes data from Kafka, processes it (schema enforcement, type casting), and can output insights in real-time.

**Tech Stack:**
*   **Language**: Python
*   **Streaming**: Apache Kafka, Apache Spark Structured Streaming
*   **Containerization**: Docker, Docker Compose
*   **Coordination**: Zookeeper

## Prerequisites
*   Docker & Docker Compose
*   Python 3.9+
*   Java (for local Spark execution if not using Docker)

## Setup & Running

1.  **Start Services**:
    Use Docker Compose to spin up the Kafka and Zookeeper cluster.
    ```bash
    docker-compose up -d
    ```

2.  **Install Dependencies** (for local execution):
    ```bash
    pip install -r requirements.txt
    ```

3.  **Start the Spark Consumer**:
    ```bash
    python spark_streaming_job.py
    ```

4.  **Start the Producer**:
    ```bash
    python kafka_producer.py
    ```

## Project Structure
*   `kafka_producer.py`: Simulator that publishes data to Kafka.
*   `spark_streaming_job.py`: Spark job for real-time processing.
*   `docker-compose.yml`: Infrastructure as Code for Kafka/Zookeeper.
*   `ncr_ride_bookings.csv`: Source data (not included in repo).
