
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/api/v1",
    tags=["Health"]
)

@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "DocuMind AI API"
    }

@router.get("/test-error")
def test_error():
    raise RuntimeError("Simulated unexpected error")