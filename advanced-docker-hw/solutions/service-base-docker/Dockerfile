FROM alpine AS model-downloader
WORKDIR /app
RUN apk --no-cache update \
    && apk --no-cache add wget make
COPY ./Makefile /app
RUN mkdir /app/weights && make download_weights
CMD [ "make", "download_weights"]


FROM python:3.10-slim as prod-without-model

WORKDIR /app

RUN apt update \
    && apt install -y curl ffmpeg libsm6 libxext6 make \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./src /app/src
COPY ./config /app/config
COPY app.py /app/
CMD ["uvicorn", "app:create_app", "--host", "0.0.0.0", "--port", "80"]

FROM prod-without-model as prod
COPY --from=model-downloader /app/weights /app/weights

FROM prod as dev

COPY requirements.dev.txt /app/
RUN pip install --no-cache-dir -r requirements.dev.txt

COPY tests /app/tests
COPY setup.cfg Makefile /app/





