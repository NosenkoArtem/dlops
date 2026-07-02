FROM python:3.12 as prod
WORKDIR /app

RUN apt update \
    && apt install -y curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.core.txt .

RUN pip install --no-cache-dir -r requirements.core.txt 

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt 

COPY main.py .

CMD python main.py


FROM prod as dev

COPY requirements.dev.txt .
RUN pip install --no-cache-dir -r requirements.dev.txt 