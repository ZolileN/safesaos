from fastapi import FastAPI

from app.api.routes.incidents import router as incidents_router

app = FastAPI(title="SafeSA API", version="0.1.0")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


app.include_router(incidents_router, prefix="/incidents", tags=["incidents"])
