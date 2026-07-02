FROM python:3.12
WORKDIR /app

RUN apt update \
    && apt install -y curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt 

COPY main.py .

CMD python main.py
