from fastapi import FastAPI, HTTPException
from typing import Optional
from mockdata import products

app = FastAPI()



@app.get("/")
def home():
    return "hi this is fastapi "

@app.get("/info")
def information():
    return "this information about the fastapi how to use and which area should be use "

@app.get("/userinfo")
def get_user(user_id: int):
    return {"user_id":user_id}


@app.get("/search")
def search(name: str):
    return {'name': name}

@app.get("/product")
def get_product(
    limit: int,
    category: Optional[str] = None
):

    return {
        "category": category,
        "limit": limit
    }

@app.get("/productlist/{id}")
def get_product(id: Optional[int]):

    for product in products:
        if product["id"] == id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")



@app.get("/producstlist")
def get_productlist(id: Optional[int] = None):

    # If ID is provided
    if id is not None:
        for product in products:
            if product["id"] == id:
                return product

        return {"message": "Product not found"}

    # If no ID provided
    return products