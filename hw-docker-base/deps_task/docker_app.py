import torch

from fastapi import FastAPI

app = FastAPI()


@app.get('/healthcheck')
def healthcheck():
    return {
        'logits': torch.rand(10).tolist(),
    }
