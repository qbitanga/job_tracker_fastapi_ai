from datetime import datetime
import uuid

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# this is what the user will send to the API when signing up
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128, description="Password must be between 8 and 128 characters long.")
    full_name: str = Field(min_length=1, max_length=100, description="Full name must be between 1 and 100 characters long.")

# this is what the API will return to the user after signing up
class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    full_name: str
    created_at: datetime


