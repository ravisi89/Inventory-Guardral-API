from fastapi import FastAPI
from app.schemas import QueryIn, APIResponse
from app.logic import match_product

app = FastAPI(title="Inventory Guardrail API")

@app.post("/recommend", response_model=APIResponse)
def recommend_products(payload: QueryIn):
    results, message = match_product(payload.query)
    return APIResponse(results=results, message=message)

@app.get("/")
def root():
    return {"status": "running", "try": "/docs"}
