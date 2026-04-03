FROM python:3.12-slim
 
WORKDIR /app
 # Cài system deps cho asyncpg, icmplib
RUN apt-get update && apt-get install -y \
    gcc libpq-dev iputils-ping \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
 
COPY . .
 # Chạy Alembic migration rồi start uvicorn
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"]

