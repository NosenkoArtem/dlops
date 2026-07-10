import torch

from fastapi import FastAPI, Request

app = FastAPI()


@app.get('/')
def root(request: Request):
    return f'Your app is working on host: {request.url.hostname} port {request.url.port}'


@app.get('/healthcheck')
def healthcheck():
    return {
        'logits': torch.rand(10).tolist(),
    }
