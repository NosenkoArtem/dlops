FROM python:3.12 as core
WORKDIR /app

RUN apt update \
    && apt install -y curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.core.txt .

RUN pip install --no-cache-dir -r requirements.core.txt 

FROM core as prod-req

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 

FROM prod-req as dev-req

COPY requirements.dev.txt .
RUN pip install --no-cache-dir -r requirements.dev.txt 

FROM prod-req as prod

COPY main.py .
CMD python main.py

FROM dev-req as dev
COPY main.py .
CMD python main.py
