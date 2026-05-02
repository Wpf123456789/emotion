from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentConfig
from ..core.prompts.agent_prompts import REVIEW_AGENT_PROMPT
import json
from datetime import datetime, timedelta

class ReviewAgent(BaseAgent):
    def __init__(self):
        config = AgentConfig(
            name="ReviewAgent",
            description="进行阶段性复盘和总结"
        )
        super().__init__(config)
        self.chain = self.create_chain(REVIEW_AGENT_PROMPT)

    async def process(
        self, 
        emotion_history: List[Dict[str, Any]], 
        analysis_history: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        try:
            response = await self.chain.ainvoke({
                "emotion_history": json.dumps(emotion_history, ensure_ascii=False),
                "analysis_history": json.dumps(analysis_history, ensure_ascii=False)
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
                    "period_summary": {
                        "start_date": datetime.now().isoformat(),
                        "end_date": datetime.now().isoformat(),
                        "total_records": 0,
                        "average_intensity": 0
                    },
                    "emotion_trends": [],
                    "stress_patterns": [],
                    "effectiveness_assessment": "",
                    "next_steps": []
                }
            }

    async def conduct_review(
        self, 
        emotion_history: List[Dict[str, Any]], 
        analysis_history: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        return await self.process(emotion_history, analysis_history)

    def should_trigger_review(
        self, 
        last_review_date: datetime, 
        record_count: int,
        intensity_variance: float
    ) -> bool:
        days_since_review = (datetime.now() - last_review_date).days
        if days_since_review >= 7:
            return True
        if record_count >= 10 and intensity_variance > 3:
            return True
        return False
