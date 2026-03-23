from typing import Optional
from pydantic import BaseModel

class create_todos(BaseModel):
    content:str
    is_compelted:bool = False
    

