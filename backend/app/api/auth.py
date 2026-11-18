from typing import Annotated
from fastapi import APIRouter, Depends, status 
from fastapi.concurrency import run_in_threadpool
from app.schemas.user import UserCreate, UserOut
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.security import hash_password
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/sign-up", response_model=UserOut, status_code=status.HTTP_201_CREATED)    
async def sign_up(user_in: UserCreate, db: Annotated[AsyncSession, Depends(get_db)]):
    hashed = await run_in_threadpool(hash_password, user_in.password)

    user = User(email=user_in.email, hashed_password=hashed, full_name=user_in.full_name)

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
