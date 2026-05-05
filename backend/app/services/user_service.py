"""User Service."""
from datetime import datetime
from typing import List
from .models.user import UserCreate, UserOut, UserInDB

_user_db: List[UserInDB] = []
_next_id = 1

class UserService:
    @staticmethod
    def create(user: UserCreate) -> UserOut:
        global _next_id
        now = datetime.utcnow()
        hashed = f"hashed_{user.password}"
        u = UserInDB(
            id=_next_id,
            email=user.email,
            full_name=user.full_name,
            is_active=user.is_active,
            is_verified=user.is_verified,
            hashed_password=hashed,
            created_at=now,
            updated_at=now,
        )
        _user_db.append(u)
        _next_id += 1
        return UserOut(
            id=u.id,
            email=u.email,
            full_name=u.full_name,
            is_active=u.is_active,
            is_verified=u.is_verified,
            created_at=u.created_at,
            updated_at=u.updated_at,
        )

    @staticmethod
    def list_all() -> List[UserOut]:
        return [UserOut(**u.dict()) for u in _user_db]

    @staticmethod
    def get_by_id(uid: int) -> UserOut | None:
        for u in _user_db:
            if u.id == uid:
                return UserOut(**u.dict())
        return None

    @staticmethod
    def delete(uid: int) -> bool:
        global _user_db
        before = len(_user_db)
        _user_db = [u for u in _user_db if u.id != uid]
        return len(_user_db) < before
