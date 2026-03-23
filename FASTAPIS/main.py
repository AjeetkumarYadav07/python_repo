# from fastapi import FastAPI , Depends
# from test import QueryParams
# app = FastAPI()

# @app.get("/")
# def home():
#     return {"helllo user how are you ?"}

# # post request

# # @app.get("/greet")
# # def greet_user(params:QueryParams):
# #     return {
# #          "message": f"Hello {params.name} and your age is {params.age} "
# #     }

# @app.get("/greet")
# def greet_user(params: QueryParams = Depends()):
#     return {
#         "message": f"Hello {params.name} and your age is {params.age}"
#     }
# @app.post("/todo")
# def todos(item:dict):
#     return {"message" : "todos created" , "item": item}



from app.app import app 

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000)