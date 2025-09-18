import fastapi
from fastapi import FastAPI

app = FastAPI() 

#path parameter order matter


#order daynamic and statics is imp 

#(agr hme statics data dikhana hai to uska order hmesha upr rhta hai and daynmic ka niche)

@app.get("/product/hello_world")
async def single_product_statics():
    return {"response": "single data Featech"}


@app.get("/product/{product_title}")
async def single_product(product_title:str):
    return {"response": "single data Featech","product_title":product_title}


