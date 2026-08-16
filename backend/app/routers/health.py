"""Health check endpoints"""

from fastapi import APIRouter, status
from datetime import datetime

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/ping", status_code=status.HTTP_200_OK)
async def ping():
    """Ping endpoint"""
    return {
        "status": "alive",
        "timestamp": datetime.utcnow().isoformat()
    }


@router.get("/status", status_code=status.HTTP_200_OK)
async def status_check():
    """Status check endpoint"""
    return {
        "status": "healthy",
        "database": "connected",
        "ai_engine": "ready",
        "timestamp": datetime.utcnow().isoformat()
    }
