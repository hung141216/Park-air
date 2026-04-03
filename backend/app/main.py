from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.database import engine
from app.models import Base
 
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: kiểm tra kết nối DB
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown
    await engine.dispose()
 
app = FastAPI(
    title="NDMS API",
    version="2.0.0",
    lifespan=lifespan
)
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
 
@app.get("/api/health")
async def health_check():
    return {"status": "ok", "version": "2.0.0"}
