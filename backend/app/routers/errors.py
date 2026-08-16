"""Error detection endpoints"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
from app.services.error_detector import ErrorDetector

router = APIRouter(prefix="/errors", tags=["errors"])


class ErrorAnalysisRequest(BaseModel):
    """Request model for error analysis"""
    title: str
    description: str
    code: Optional[str] = None
    language: Optional[str] = "python"
    context: Optional[str] = None


class ErrorDetail(BaseModel):
    """Error detail model"""
    type: str
    severity: str
    line: Optional[int] = None
    message: str
    suggestion: Optional[str] = None


class ErrorAnalysisResponse(BaseModel):
    """Response model for error analysis"""
    status: str
    title: str
    errors: List[ErrorDetail]
    analysis: str
    confidence: float


error_detector = ErrorDetector()


@router.post("/detect", response_model=ErrorAnalysisResponse, status_code=status.HTTP_200_OK)
async def detect_errors(request: ErrorAnalysisRequest) -> ErrorAnalysisResponse:
    """
    Detect errors in the provided problem statement
    
    Args:
        request: Error analysis request
        
    Returns:
        ErrorAnalysisResponse: Analysis results with detected errors
    """
    try:
        result = await error_detector.analyze(request)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error analysis failed: {str(e)}"
        )


@router.get("/types")
async def get_error_types():
    """
    Get list of supported error types
    """
    return {
        "error_types": [
            "logic",
            "syntax",
            "algorithm",
            "data",
            "performance",
            "semantic"
        ]
    }


@router.get("/languages")
async def get_supported_languages():
    """
    Get list of supported programming languages
    """
    return {
        "languages": [
            "python",
            "javascript",
            "java",
            "cpp",
            "csharp",
            "go",
            "rust",
            "php"
        ]
    }
