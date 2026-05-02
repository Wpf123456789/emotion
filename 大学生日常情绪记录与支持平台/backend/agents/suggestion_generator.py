from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentConfig
from ..core.prompts.agent_prompts import SUGGESTION_GENERATOR_PROMPT
import json

class SuggestionGeneratorAgent(BaseAgent):
    def __init__(self):
        config = AgentConfig(
            name="SuggestionGenerator",
            description="生成个性化支持建议"
        )
        super().__init__(config)
        self.chain = self.create_chain(SUGGESTION_GENERATOR_PROMPT)

    async def process(
        self, 
        user_history: str, 
        emotion_state: Dict[str, Any], 
        stress_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        try:
            response = await self.chain.ainvoke({
                "user_history": user_history,
                "emotion_state": json.dumps(emotion_state, ensure_ascii=False),
                "stress_analysis": json.dumps(stress_analysis, ensure_ascii=False)
            })
            result_text = response['text'] if isinstance(response, dict) else str(response)
            result_text = result_text.strip()
            
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.startswith("```"):
                result_text = result_text[3:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return {
                "success": True,
                "data": result,
                "raw_response": result_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "data": {
                    "suggestions": [
                        {
                            "type": "immediate",
                            "title": "深呼吸放松",
                            "description": "尝试做几次深呼吸，帮助缓解紧张情绪",
                            "actionable": True
                        }
                    ]
                }
            }

    async def generate(
        self, 
        user_history: str, 
        emotion_state: Dict[str, Any], 
        stress_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        return await self.process(user_history, emotion_state, stress_analysis)
