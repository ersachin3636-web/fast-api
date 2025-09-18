import fastapi
from fastapi import FastAPI

app = FastAPI() # ye ek objact hai eske andr bahut sare method honge

# path parametr with https 
 
#http method hote hai like
#get(esme read and featch kete hai )
#post(insert krna hai data server pr)
#put(update krne ke liye data)
#patch(partial update krne ke liya)
#delete

#------GET Request Read or Featch All Data-----------#

@app.get("/product")
async def all_product():
    return {"response": "All Product"}

#------GET Request Read or Featch single Data-----------#

@app.get("/product/{product_id}")
async def Single_product(product_id:int):    # type define ki ye int hoga
    return {"response": "single Data featched","product_id":
            product_id}

#------post Request Create or insert Data-----------#

@app.post("/product")
async def create_product(new_product:dict):
    return {"response": "All created","new product":new_product}

#------put Request update Data (complate data update krte hai)-----------#

@app.put("/product/{product_id}")
async def Update_product(new_updated_product:dict,product_id:int):
    return {"response": "Complate data updated ",
            "Product_id":product_id, "new updated data":new_updated_product}



#------patch Request update Data partial (jab hm ek do field update krte haito ues hota hai)-----------#

@app.patch("/product/{product_id}")
async def partial_product(new_updated_product:dict,product_id:int):
    return {"response": "Partial data updated ",
            "Product_id":product_id, "new updated data":new_updated_product}


#------DELETE Request -----------#

@app.delete("/product/{product_id}")
async def delete_product(product_id:int):
    return {"response": "data delete","product_id":product_id}