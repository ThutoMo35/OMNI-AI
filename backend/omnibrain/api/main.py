from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from omnibrain.api.routes import router

app = FastAPI(
    title="Omnibrain AI API",
    version="0.1.0",
    description="Foundation API for the Omnibrain AI collaborative research platform.",
)

# Restrict origins before deployment. This permissive local setting must not be
# copied into a production deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

app.include_router(router, prefix="/api/v1")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "omnibrain-ai"}
