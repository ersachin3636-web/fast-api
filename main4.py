from typing import Optional, List
from sqlmodel import SQLModel, Field, Session, create_engine, select
from fastapi import FastAPI
from contextlib import asynccontextmanager

# -------------------
# Database Config
# -------------------
postgresql_url = "postgresql://postgres.nbrqiwtkdrcmxhfqbtpz:sachin123@aws-1-ap-southeast-1.pooler.supabase.com:6543/postgres"
engine = create_engine(postgresql_url, echo=True)

# -------------------
# Model
# -------------------
class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    price: float
    is_offer: bool = False

# -------------------
# DB Setup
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
def create_item(item: Item):
    with Session(engine) as session:
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

@app.get("/items/", response_model=List[Item])
def read_items():
    with Session(engine) as session:
        items = session.exec(select(Item)).all()
        return items
