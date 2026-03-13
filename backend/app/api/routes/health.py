from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def root():
    return {"message": "AI Digital Twin API"}

@router.get("/health")
async def health_check():
    return {"status": "healthy"}