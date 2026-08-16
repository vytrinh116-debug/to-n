"""LLM-based error analyzer"""

import json
from typing import Dict, Any
from app.config import settings

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class LLMAnalyzer:
    """Analyze errors using OpenAI LLM"""
    
    def __init__(self):
        if OPENAI_AVAILABLE and settings.OPENAI_API_KEY:
            openai.api_key = settings.OPENAI_API_KEY
        self.model = settings.OPENAI_MODEL
    
    async def analyze(self, input_text: str) -> Dict[str, Any]:
        """
        Analyze input using OpenAI
        
        Args:
            input_text: Problem description to analyze
            
        Returns:
            Dictionary with analysis results
        """
        if not OPENAI_AVAILABLE:
            return self._mock_analysis()
        
        prompt = self._prepare_prompt(input_text)
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert error detection assistant. Analyze the given problem and identify any errors."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            result_text = response.choices[0].message.content
            return self._parse_response(result_text)
        except Exception as e:
            print(f"Error calling OpenAI: {e}")
            return self._mock_analysis()
    
    def _prepare_prompt(self, input_text: str) -> str:
        """
        Prepare prompt for LLM
        
        Args:
            input_text: Input problem text
            
        Returns:
            Formatted prompt
        """
        return f"""
        Analyze the following problem and detect any errors:
        
        {input_text}
        
        Please provide:
        1. List of errors found (type, severity, message, suggestion)
        2. Overall analysis
        3. Confidence level (0.0 to 1.0)
        
        Format your response as JSON with keys: errors (list), analysis (string), confidence (float)
        """
    
    def _parse_response(self, response_text: str) -> Dict[str, Any]:
        """
        Parse LLM response
        
        Args:
            response_text: LLM response text
            
        Returns:
            Parsed response dictionary
        """
        try:
            # Try to extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                return json.loads(json_str)
        except:
            pass
        
        return self._mock_analysis()
    
    def _mock_analysis(self) -> Dict[str, Any]:
        """
        Return mock analysis for demo purposes
        
        Returns:
            Mock analysis result
        """
        return {
            "errors": [
                {
                    "type": "logic",
                    "severity": "high",
                    "line": 2,
                    "message": "Logic error detected",
                    "suggestion": "Review the algorithm logic"
                }
            ],
            "analysis": "Demo analysis result. Connect OpenAI API for real analysis.",
            "confidence": 0.85
        }
