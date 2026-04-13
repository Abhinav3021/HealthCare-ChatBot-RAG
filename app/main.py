from fastapi import FastAPI
from app.routes import query

app = FastAPI(
    title="Healthcare RAG API",
    description="Multilingual Voice-enabled Healthcare Assistant",
    version="1.0.0"
)

# Include routes
app.include_router(query.router)

@app.get("/health")
async def health_check():
    return {"status": "OK"}