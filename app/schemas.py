from pydantic import BaseModel

class QueryIn(BaseModel):
    query: str

class ResultOut(BaseModel):
    name: str
    price: float

class APIResponse(BaseModel):
    results: list[ResultOut]
    message: str
