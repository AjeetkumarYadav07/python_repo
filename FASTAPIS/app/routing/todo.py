from fastapi import APIRouter

router = APIRouter(prefix="/todo")

@router.get("")
def index():
    return {"message": "This is the TODO router"}
