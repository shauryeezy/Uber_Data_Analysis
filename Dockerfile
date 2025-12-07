FROM python:3.9-slim

# Install Java (Required for Spark)
RUN apt-get update && \
    apt-get install -y default-jdk procps && \
    apt-get clean;

# Install Python dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy scripts
COPY spark_streaming_job.py .
COPY ncr_ride_bookings.csv .

# Default command
CMD ["python", "spark_streaming_job.py"]
