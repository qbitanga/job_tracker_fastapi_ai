from sqlalchemy import select
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status 
from fastapi.concurrency import run_in_threadpool
from app.schemas.user import UserCreate, UserOut
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.security import hash_password
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/sign-up", response_model=UserOut, status_code=status.HTTP_201_CREATED)    
async def sign_up(user_in: UserCreate, db: Annotated[AsyncSession, Depends(get_db)]):
    email = user_in.email.lower()
    
    result = await db.execute(select(User).where(User.email == email))

    if result.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    
    hashed = await run_in_threadpool(hash_password, user_in.password)

    user = User(email=email, hashed_password=hashed, full_name=user_in.full_name)

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
