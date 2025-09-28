from fastapi import FastAPI
from app.api.routes import router as productos_router

app = FastAPI(title="API Panadería", version="1.0.0")

app.include_router(productos_router)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok"}
