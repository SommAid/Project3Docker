FROM python:3.12-slim

# Creates a directory for the data folder
RUN mkdir /data

# Copies the data folder
COPY data/ /data/

# Sets the working directory
WORKDIR /app
COPY . .

# Run the application script when the container starts
CMD ["python", "main.py"]