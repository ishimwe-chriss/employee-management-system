#endpoint dependencies for FastAPI routes, including user authentication and database session management.

from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.core.security import decode_access_token
from app.repositories.user_repository import UserRepository

# OAuth2PasswordBearer instance for handling token-based authentication. The tokenUrl parameter specifies the endpoint where clients can obtain an access token.
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/login"
)

# Dependency function to retrieve the current authenticated user based on the provided JWT token. It verifies the token, decodes it, and fetches the corresponding user from the database. If any validation fails, it raises an HTTP 401 Unauthorized exception.
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")

        if not user_id:
            raise credentials_exception

        user_uuid = UUID(user_id)

    except Exception:
        raise credentials_exception

    user_repository = UserRepository(db)
    user = await user_repository.get_by_id(user_uuid)

    if user is None or not user.is_active:
        raise credentials_exception

    return user