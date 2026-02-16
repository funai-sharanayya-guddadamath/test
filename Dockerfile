# Use an official lightweight Python image.
FROM python:3.10-slim

# Allow statements and log messages to immediately appear in the Knative logs
ENV PYTHONUNBUFFERED True

# Set the working directory in the container
WORKDIR /app

# Copy local code to the container image.
COPY . ./

# Install production dependencies.
RUN pip install --no-cache-dir -r requirements.txt

# Run the web service on container startup. 
# We use gunicorn to handle multiple concurrent requests.
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 main:app