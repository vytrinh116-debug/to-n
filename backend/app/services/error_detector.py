"""Error detection service"""

from typing import Optional, List
from app.routers.errors import ErrorAnalysisRequest, ErrorAnalysisResponse, ErrorDetail
from app.ai.llm_analyzer import LLMAnalyzer


class ErrorDetector:
    """Main error detection service"""
    
    def __init__(self):
        self.llm_analyzer = LLMAnalyzer()
    
    async def analyze(self, request: ErrorAnalysisRequest) -> ErrorAnalysisResponse:
        """
        Analyze problem for errors
        
        Args:
            request: Error analysis request
            
        Returns:
            ErrorAnalysisResponse: Analysis results
        """
        # Prepare analysis input
        analysis_input = f"""
        Title: {request.title}
        Description: {request.description}
        Language: {request.language}
        Code: {request.code if request.code else 'N/A'}
        Context: {request.context if request.context else 'N/A'}
        """
        
        # Get analysis from LLM
        analysis_result = await self.llm_analyzer.analyze(analysis_input)
        
        # Parse results
        errors = self._parse_errors(analysis_result)
        
        return ErrorAnalysisResponse(
            status="success",
            title=request.title,
            errors=errors,
            analysis=analysis_result.get("analysis", ""),
            confidence=analysis_result.get("confidence", 0.85)
        )
    
    def _parse_errors(self, analysis_result: dict) -> List[ErrorDetail]:
        """
        Parse analysis result into ErrorDetail objects
        
        Args:
            analysis_result: Raw analysis result
            
        Returns:
            List of ErrorDetail objects
        """
        errors = []
        for error in analysis_result.get("errors", []):
            errors.append(ErrorDetail(
                type=error.get("type", "unknown"),
                severity=error.get("severity", "medium"),
                line=error.get("line"),
                message=error.get("message", ""),
                suggestion=error.get("suggestion")
            ))
        return errors
