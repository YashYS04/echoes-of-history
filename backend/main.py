from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import alt_history, debates, saves, timelines, worlds, websocket
from api.rate_limit import InMemoryRateLimitMiddleware
from core.config import get_settings
import uvicorn

settings = get_settings()

app = FastAPI(title=settings.app_name, version="1.0.0")

app.add_middleware(InMemoryRateLimitMiddleware, max_requests_per_minute=settings.rate_limit_per_minute)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        *[origin.strip() for origin in __import__("os").getenv("FRONTEND_ORIGINS", "").split(",") if origin.strip()],
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(worlds.router, prefix="/worlds", tags=["worlds"])
app.include_router(timelines.router, prefix="/timelines", tags=["timelines"])
app.include_router(debates.router, prefix="/debates", tags=["debates"])
app.include_router(alt_history.router, prefix="/alt-history", tags=["alternate-history"])
app.include_router(saves.router, prefix="/saves", tags=["saves"])
app.include_router(websocket.router, prefix="/ws", tags=["websocket"])

@app.get("/")
async def root():
    return {"message": "Echoes of History API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
