FROM python:3.12 as model-downloader

ARG FILE_SERVER_URL
ENV FILE_SERVER_URL=${FILE_SERVER_URL}

WORKDIR /app
RUN pip install requests --no-cache-dir
COPY build/download_model.py /app/
COPY model.json /app/
RUN python download_model.py


FROM python:3.12
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt 

COPY --from=model-downloader /app/model.cbm /app/data/model.cbm
COPY main.py /app/

CMD python main.py