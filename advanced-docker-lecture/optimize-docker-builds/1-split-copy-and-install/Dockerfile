FROM python:3.12
WORKDIR /app

RUN apt update
RUN apt install -y curl
RUN rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install -r requirements.txt 

COPY main.py .

CMD python main.py
