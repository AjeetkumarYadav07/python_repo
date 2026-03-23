from fastapi import FastAPI , Request
from mackData import products


app = FastAPI()

@app.get("/")
def home():
    return "Hello user welcome"


@app.get("/contact")
def contact():
    return "Hello you can contact us from here!"


@app.get("/products")
def get_products():
    return products


@app.get("/products/{product_id}")
def get_product_byId(product_id:int):
    for item in products:
        if item.get("id") == product_id:
            return item 
    
    return {
        "error":"Nothing is found "
    }


# @app.get("/greet")
# def greet(name:str , age:int):
#     return {
#        "greet": f"Hello {name}, how are You and your age is {age} ?"
#     }

@app.get("/greet")
def greet_user(request:Request):
    query_params = dict(request.query_params)
    print(query_params)
    return {
        "greet": f"Hello {query_params.get('name')}, Your age is {query_params.get('age') }  more is {query_params.get("class")} " 
    }

