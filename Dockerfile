# Use Python 3.12 slim image as base
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY joke_generator.py .

# Expose port 8000
EXPOSE 8000

# Run the application
CMD ["uvicorn", "joke_generator:app", "--host", "0.0.0.0", "--port", "8000"]

