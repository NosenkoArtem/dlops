import json
import os

import requests

FILE_SERVER_URL = os.getenv("FILE_SERVER_URL")


def load_model_name() -> str:
    with open("model.json", "r") as f:
        return json.load(f)["model_name"]


def download_model(model_name: str):
    resp = requests.get(f"{FILE_SERVER_URL}/{model_name}")
    with open(model_name, "wb") as f:
        f.write(resp.content)


if __name__ == "__main__":
    download_model(load_model_name())
