from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str
    price: float
    is_offer: bool = False
    password: str = "i dont know"

class ItemResponse(BaseModel):
    name: str
    price: float
    is_offer: bool = False

@app.post("/items/", response_model=ItemResponse)
def create_item(item: Item):
    return {
        "name": item.name,
        "price": item.price,
        "is_offer": item.is_offer
    }
