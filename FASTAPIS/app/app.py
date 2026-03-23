from fastapi import FastAPI , Depends
from test import QueryParams
from app.routing import todo
app = FastAPI()


app.include_router(todo.router)

def home():
    return {"helllo user how are you  ki  me je ?"}

# post request

# @app.get("/greet")
# def greet_user(params:QueryParams):
#     return {
#          "message": f"Hello {params.name} and your age is {params.age} "
#     }

@app.get("/greet")
def greet_user(params: QueryParams = Depends()):
    return {
        "message": f"Hello {params.name} and your age is {params.age}"
    }
@app.post("/todos")
def todos(item:dict):
    return {"message" : "todos created" , "item": item}

