from typing import Dict, Any
from .base_agent import BaseAgent, AgentConfig
from ..core.prompts.agent_prompts import STRESS_CLASSIFIER_PROMPT
import json

class StressClassifierAgent(BaseAgent):
    def __init__(self):
        config = AgentConfig(
            name="StressClassifier",
            description="识别和分类压力来源"
        )
        super().__init__(config)
        self.chain = self.create_chain(STRESS_CLASSIFIER_PROMPT)

    async def process(self, text_analysis: Dict[str, Any], emotion_analysis: Dict[str, Any]) -> Dict[str, Any]:
        try:
            response = await self.chain.ainvoke({
                "text_analysis": json.dumps(text_analysis, ensure_ascii=False),
                "emotion_analysis": json.dumps(emotion_analysis, ensure_ascii=False)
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
                    "primary_stress": "unknown",
                    "secondary_stress": [],
                    "stress_level": 5,
                    "trigger_events": [],
                    "affected_areas": []
                }
            }

    async def classify(self, text_analysis: Dict[str, Any], emotion_analysis: Dict[str, Any]) -> Dict[str, Any]:
        return await self.process(text_analysis, emotion_analysis)
