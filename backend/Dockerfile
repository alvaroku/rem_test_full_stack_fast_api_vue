FROM python:3.11-slim
WORKDIR /app

# Install system dependencies for PostgreSQL
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN python3 -m pip install --upgrade pip
RUN python3 -m pip install --no-cache-dir -r requirements.txt
COPY . /app
ENV DATABASE_URL=${DATABASE_URL}
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
