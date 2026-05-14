from unicodedata import name

from fastapi import FastAPI, HTTPException, Request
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

# This endpoint demonstrates how to access query parameters using the function parameters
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
# This endpoint demonstrates how to access path parameters using the function parameters
@app.get("/productlist/{id}")
def get_product(id: Optional[int]):

    for product in products:
        if product["id"] == id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


# This endpoint demonstrates how to access query parameters using the function parameters with default values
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



# This endpoint demonstrates how to access query parameters using the Request object

@app.get("/user")
def user(request: Request):
    query_params = request.query_params
    print(query_params)
    return {
        "user": f"my name is {query_params.get('name')} and i'm a software developer {query_params.get('age')} years old"
    }