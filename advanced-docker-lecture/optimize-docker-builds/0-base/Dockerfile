FROM python:3.12
WORKDIR /app

RUN apt update
RUN apt install -y curl

COPY . .

RUN pip install -r requirements.txt 

CMD python main.py
