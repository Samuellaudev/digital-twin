from fastapi import APIRouter

from app.core.config import USE_S3

router = APIRouter()

@router.get("/")
async def root():
    return {
        "message": "AI Digital Twin API",
        "memory_enabled": True,
        "storage": "S3" if USE_S3 else "local",
    }

@router.get("/health")
async def health_check():
    return {"status": "healthy", "use_s3": USE_S3}
