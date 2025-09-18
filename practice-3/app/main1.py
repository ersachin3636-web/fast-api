import fastapi
from fastapi import FastAPI
from enum import Enum

app = FastAPI() 


#path parameter predefine value 
#(abhi  mai jo define kru vhi  category aaye uske liye hme enum import krna hota hai)

class PruductCategory(str,Enum):
    book="books"
    clothing = "clothings"
    electronics = "electronics"

@app.get("/product/{category}")
async def single_product(category:PruductCategory):
    return {"response": " Product Featech","category":category}


