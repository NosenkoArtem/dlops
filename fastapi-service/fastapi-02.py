from typing import Optional
from typing import Union

import uvicorn
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None


class ItemOut(BaseModel):
    item_name: str
    item_id: int
    price: int


@app.get("/hello")
def hello():
    """
    Простейшний ендпоинт, возращающий hello world
    :return:
    """
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[int] = None):
    """
    :param item_id: path параметр
    :param q: query параметр
    :return:
    """
    # logic get item (item_id)

    return {"item_id": item_id, "q": q}

@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    """
    :param item_id: path параметр
    :param item: данные передающиеся в теле запроса в виде json
    :return:
    """
    return {"item_name": item.name, "price": item.price}


@app.post("/items_new/{item_id}", response_model=ItemOut)
def create_item_new(item_id: int, item: Item) -> ItemOut:
    """
    Тоже самое, что предыдущие, но с проставленным
    response_model (Теперь в документации есть пример возвращаемых данных)
    """

    return ItemOut(**{"item_name": item.name, "item_id": item_id, "price": item.price})

uvicorn.run(app, host='0.0.0.0', port=8070)
