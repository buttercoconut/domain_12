# models/user.py
from pydantic import BaseModel, EmailStr
from typing import Optional

class User(BaseModel):
    id: int
    email: EmailStr
    name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    # Additional fields can be added as needed
