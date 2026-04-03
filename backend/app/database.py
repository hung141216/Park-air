from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
import os
 
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://ndms_user:ndms_secret@localhost:5432/ndms"
)
 
engine = create_async_engine(
    DATABASE_URL,
    echo=True,        # Log SQL queries (tắt ở production)
    pool_size=10,
    max_overflow=20,
)
 
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
 
Base = declarative_base()
 
# Dependency injection cho FastAPI routes
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
