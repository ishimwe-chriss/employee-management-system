from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.users import router as users_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Employee Management System REST API",
    version="1.0.0",
    debug=settings.DEBUG
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(users_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "Employee Management System API is running",
        "status": "success"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
