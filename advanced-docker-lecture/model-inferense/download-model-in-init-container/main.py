import uvicorn
from catboost import CatBoostRegressor
from fastapi import FastAPI

app = FastAPI()

model = CatBoostRegressor().load_model("data/model.cbm")


@app.get("/")
def predict() -> float:
    random_input = [2, 4, 6, 8]
    return model.predict(random_input)


if __name__ == "__main__":
    uvicorn.run(app, host='0.0.0.0')
