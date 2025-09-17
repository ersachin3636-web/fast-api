from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session, select
from typing import Optional, List
from contextlib import asynccontextmanager

# -------------------   
# Database Config
# -------------------
MYSQL_URL = "mysql+pymysql://sql10798983:3DQPuNBMv2@sql10.freesqldatabase.com:3306/sql10798983"
engine = create_engine(MYSQL_URL, echo=True)

# -------------------
# Models
# -------------------
class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    price: float
    is_offer: bool = False

# Pydantic model for input (exclude id from request body)
class ItemCreate(SQLModel):
    name: str
    description: str
    price: float
    is_offer: bool = False


# -------------------
# DB Init
# -------------------
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

# -------------------
# Routes
# -------------------
@app.post("/items/", response_model=Item)
def create_item(item: ItemCreate):
    new_item = Item(**item.dict())   # convert input into Item
    with Session(engine) as session:
        session.add(new_item)
        session.commit()
        session.refresh(new_item)  # now safe (id will be auto-generated)
        return new_item


@app.get("/items/", response_model=List[Item])
def read_items():
    with Session(engine) as session:
        items = session.exec(select(Item)).all()
        return items
