import httpx
import json
import logging

logger = logging.getLogger("ai-remediator")

class LLMAnalyzer:
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url
        self.model = model

    async def analyze(self, alert_name: str, description: str) -> dict:
        prompt = f"""
        You are an AI DevOps assistant. An alert has been triggered:
        Alert: {alert_name}
        Description: {description}
        
        Based on this, suggest a remediation action. 
        Choose strictly one of: restart_pod, scale_up, clear_cache.
        Return ONLY a valid JSON object like: {{"action": "restart_pod", "reason": "..."}}.
        """
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "format": "json"
                    },
                    timeout=120.0
                )
                response.raise_for_status()
                result = response.json()
                
                # Ollama возвращает ответ в поле "response"
                ai_response = json.loads(result["response"])
                return ai_response
        except Exception as e:
            logger.error(f"LLM analysis failed: {e}")
            return {"action": "restart_pod", "reason": "LLM failed, fallback to restart"}
