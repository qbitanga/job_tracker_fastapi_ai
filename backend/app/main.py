from fastapi import FastAPI, Depends
from app.core.config import settings
from datetime import datetime
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.db.session import get_db
from app.api import auth
from scalar_fastapi import add_scalar_reference, Theme

app = FastAPI(title=settings.app_name)

app.include_router(auth.router)

@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API"}

@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}

# DI example in FastAPI

# dependency function
async def get_time():
    return datetime.now().strftime("%H:%M:%S")

# use Annotated and Depends to inject a dependency
@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    return {"message": now}

# another example
@app.get("/greeting")
async def greeting(now: Annotated[str, Depends(get_time)]):
    return {"message": f"Hello, it is {now}"}


add_scalar_reference(
    app,
    route="/scalar",
    theme=Theme.BLUE_PLANET, 
    dark_mode=True
)