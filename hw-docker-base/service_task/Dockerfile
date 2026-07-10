FROM python:3.12-slim

# opencv-python нужны libGL и glib в рантайме
RUN apt-get update && apt-get install -y --no-install-recommends \
        libgl1 \
        libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# зависимости раньше кода, чтобы кэш слоя жил, пока меняется только код
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5004

CMD ["python", "-m", "uvicorn", "app:create_app", "--host", "0.0.0.0", "--port", "5004"]
