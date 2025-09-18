import fastapi
from fastapi import FastAPI

#path parameter with type

app = FastAPI() 

#parameter with simple

# @app.get("/product/{product_id}")
# async def single_product(product_id):
#     return {"response": "single data Featech","product_id":product_id}


#parameter with type int

# @app.get("/product/{product_id}")
# async def single_product(product_id:int):
#     return {"response": "single data Featech","product_id":product_id}


#parameter with type string

@app.get("/product/{product_title}")
async def single_product(product_title:str):
    return {"response": "single data Featech","product_title":product_title}