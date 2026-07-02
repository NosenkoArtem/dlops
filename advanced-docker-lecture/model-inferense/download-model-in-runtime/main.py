import json
import os

import requests
import uvicorn
from catboost import CatBoostRegressor
from fastapi import FastAPI

app = FastAPI()

FILE_SERVER_URL = os.getenv("FILE_SERVER_URL")


def load_model_name() -> str:
    with open("model.json", "r") as f:
        return json.load(f)["model_name"]


def download_model(model_name: str):
    resp = requests.get(f"{FILE_SERVER_URL}/{model_name}")
    with open(model_name, "wb") as f:
        f.write(resp.content)


def load_model() -> CatBoostRegressor:
    download_model(load_model_name())
    return CatBoostRegressor().load_model("data/model.cbm")


model = load_model()


@app.get("/")
def predict() -> float:
    random_input = [2, 4, 6, 8]
    return model.predict(random_input)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")
