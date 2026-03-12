from pydantic import BaseModel

# FastAPI 데이터 모델정의
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
