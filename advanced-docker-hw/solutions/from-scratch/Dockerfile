FROM python:3.10-slim as prod
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

CMD [ "python", "main.py" ]

FROM prod as dev

COPY requirements.dev.txt .
RUN pip install --no-cache-dir -r requirements.dev.txt
