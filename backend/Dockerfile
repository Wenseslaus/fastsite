# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# system deps
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy application
COPY . .

# expose port
EXPOSE 5000

# env vars will be provided by compose or runtime
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:5000"]
