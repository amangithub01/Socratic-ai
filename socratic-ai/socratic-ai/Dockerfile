FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all source code
COPY . .

# Copy env if exists (will be overridden by Cloud Run env vars)
COPY .env.example .env

# Expose ports for all agents + main app
EXPOSE 8000 10001 10002 10003

# Start script launches all agents + main tutor
COPY start.sh .
RUN chmod +x start.sh

CMD ["./start.sh"]
